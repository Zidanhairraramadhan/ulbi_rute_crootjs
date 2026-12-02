#!/usr/bin/env python3
"""Render ulbi.geojson as an antialiased static XYZ PNG tile pyramid."""
from __future__ import annotations

import argparse
import json
import math
import shutil
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "ulbi.geojson"
TILE_SIZE = 256
SUPERSAMPLE = 2

BG = "#f8fafc"
GRID_COLOR = "#eef2f6"
ROAD_CASING = "#cbd5e1"
ROAD_FILL = "#ffffff"
BUILDING_SHADOW = "#dbe3ec"
BUILDING_FILL = "#1e293b"
BUILDING_OUTLINE = "#0f172a"
POINT_FILL = "#0284c7"
POINT_OUTLINE = "#ffffff"


def lonlat_to_pixel(lon: float, lat: float, zoom: int, scale: int = 1) -> tuple[float, float]:
    lat = max(-85.05112878, min(85.05112878, lat))
    n = 2**zoom
    size = TILE_SIZE * scale
    x = (lon + 180.0) / 360.0 * n * size
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n * size
    return x, y


def extract_geometries(geom):
    if not geom:
        return
    kind, coords = geom.get("type"), geom.get("coordinates")
    if not coords:
        return
    if kind == "Polygon":
        yield "polygon", coords[0]
    elif kind == "MultiPolygon":
        for poly in coords:
            yield "polygon", poly[0]
    elif kind == "LineString":
        yield "line", coords
    elif kind == "MultiLineString":
        for line in coords:
            yield "line", line
    elif kind == "Point":
        yield "point", [coords]
    elif kind == "MultiPoint":
        for pt in coords:
            yield "point", [pt]


def render_tile(features, z: int, x: int, y: int) -> Image.Image:
    s = SUPERSAMPLE
    size = TILE_SIZE * s
    img = Image.new("RGB", (size, size), BG)
    draw = ImageDraw.Draw(img)
    left, top = x * size, y * size

    # Subtle background grid for spatial orientation
    step = 64 * s
    for gx in range(0, size, step):
        draw.line([(gx, 0), (gx, size)], fill=GRID_COLOR, width=s)
    for gy in range(0, size, step):
        draw.line([(0, gy), (size, gy)], fill=GRID_COLOR, width=s)

    road_width = max(3, int((z - 12) * 1.4)) * s

    # Pass 1: Road casings
    for feature in features:
        for kind, coords in extract_geometries(feature.get("geometry")):
            if kind != "line":
                continue
            pts = [(px - left, py - top) for px, py in (lonlat_to_pixel(c[0], c[1], z, s) for c in coords)]
            if len(pts) >= 2:
                draw.line(pts, fill=ROAD_CASING, width=road_width + 3 * s, joint="curve")

    # Pass 2: Road inner fill
    for feature in features:
        for kind, coords in extract_geometries(feature.get("geometry")):
            if kind != "line":
                continue
            pts = [(px - left, py - top) for px, py in (lonlat_to_pixel(c[0], c[1], z, s) for c in coords)]
            if len(pts) >= 2:
                draw.line(pts, fill=ROAD_FILL, width=road_width, joint="curve")

    # Pass 3: Building shadows & footprints
    shadow_off = max(2, (z - 13)) * s
    for feature in features:
        for kind, coords in extract_geometries(feature.get("geometry")):
            if kind != "polygon":
                continue
            pts = [(px - left, py - top) for px, py in (lonlat_to_pixel(c[0], c[1], z, s) for c in coords)]
            if len(pts) >= 3:
                shadow_pts = [(px + shadow_off, py + shadow_off) for px, py in pts]
                draw.polygon(shadow_pts, fill=BUILDING_SHADOW)
                draw.polygon(pts, fill=BUILDING_FILL, outline=BUILDING_OUTLINE)

    # Pass 4: Point features
    r = max(3, (z - 13) * 2) * s
    for feature in features:
        for kind, coords in extract_geometries(feature.get("geometry")):
            if kind != "point":
                continue
            px, py = lonlat_to_pixel(coords[0][0], coords[0][1], z, s)
            cx, cy = px - left, py - top
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=POINT_FILL, outline=POINT_OUTLINE, width=max(1, s))

    return img.resize((TILE_SIZE, TILE_SIZE), Image.Resampling.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description="Buat tile raster XYZ PNG dari ulbi.geojson")
    parser.add_argument("--min-zoom", type=int, default=14)
    parser.add_argument("--max-zoom", type=int, default=19)
    parser.add_argument("--output", type=Path, default=ROOT / "tiles")
    parser.add_argument("--clean", action="store_true", help="Hapus folder tile lama sebelum generate")
    args = parser.parse_args()

    if args.min_zoom < 0 or args.max_zoom > 22 or args.min_zoom > args.max_zoom:
        parser.error("Rentang zoom harus 0 <= min-zoom <= max-zoom <= 22")

    if args.clean and args.output.exists():
        shutil.rmtree(args.output)

    features = json.loads(SOURCE.read_text(encoding="utf-8"))["features"]
    coords = []
    for feature in features:
        for _, line in extract_geometries(feature.get("geometry")):
            coords.extend((p[0], p[1]) for p in line)

    min_lon, max_lon = min(p[0] for p in coords), max(p[0] for p in coords)
    min_lat, max_lat = min(p[1] for p in coords), max(p[1] for p in coords)

    count = 0
    tile_index = {
        "scheme": "XYZ",
        "tile_size": TILE_SIZE,
        "min_zoom": args.min_zoom,
        "max_zoom": args.max_zoom,
        "bounds": {
            "min_lon": round(min_lon, 6),
            "max_lon": round(max_lon, 6),
            "min_lat": round(min_lat, 6),
            "max_lat": round(max_lat, 6),
        },
        "zooms": {},
    }

    for z in range(args.min_zoom, args.max_zoom + 1):
        nw = lonlat_to_pixel(min_lon, max_lat, z)
        se = lonlat_to_pixel(max_lon, min_lat, z)
        x0, x1 = int(nw[0] // TILE_SIZE), int(se[0] // TILE_SIZE)
        y0, y1 = int(nw[1] // TILE_SIZE), int(se[1] // TILE_SIZE)
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                dest = args.output / str(z) / str(x) / f"{y}.png"
                dest.parent.mkdir(parents=True, exist_ok=True)
                render_tile(features, z, x, y).save(dest, optimize=True)
                tile_index["zooms"].setdefault(str(z), []).append({"x": x, "y": y})
                count += 1

    tile_index["tile_count"] = count
    (args.output / "tile-index.json").write_text(
        json.dumps(tile_index, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"{count} tiles PNG dibuat: z{args.min_zoom}-z{args.max_zoom} di {args.output}")
    print(f"Extent sumber: lon {min_lon:.6f}..{max_lon:.6f}, lat {min_lat:.6f}..{max_lat:.6f}")


if __name__ == "__main__":
    main()
