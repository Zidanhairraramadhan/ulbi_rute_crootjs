#!/usr/bin/env python3
"""Render the campus GeoJSON as a static XYZ PNG tile pyramid."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "ulbi.geojson"
TILE_SIZE = 256
BG = "#f5f7fa"
ROAD = "#aab6c2"
BUILDING = "#28384b"


def lonlat_to_pixel(lon: float, lat: float, zoom: int) -> tuple[float, float]:
    lat = max(-85.05112878, min(85.05112878, lat))
    n = 2**zoom
    x = (lon + 180.0) / 360.0 * n * TILE_SIZE
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n * TILE_SIZE
    return x, y


def paths(geom):
    if not geom:
        return
    kind, coords = geom["type"], geom["coordinates"]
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


def render_tile(features, z: int, x: int, y: int) -> Image.Image:
    img = Image.new("RGB", (TILE_SIZE, TILE_SIZE), BG)
    draw = ImageDraw.Draw(img)
    left, top = x * TILE_SIZE, y * TILE_SIZE
    for feature in features:
        for kind, coords in paths(feature.get("geometry")):
            points = [lonlat_to_pixel(lon, lat, z) for lon, lat, *_ in coords]
            points = [(px - left, py - top) for px, py in points]
            if kind == "polygon" and len(points) >= 3:
                draw.polygon(points, fill=BUILDING, outline="#142235")
            elif kind == "line" and len(points) >= 2:
                draw.line(points, fill=ROAD, width=3, joint="curve")
    return img


def main():
    parser = argparse.ArgumentParser(description="Buat tile raster XYZ PNG dari ulbi.geojson")
    parser.add_argument("--min-zoom", type=int, default=14)
    parser.add_argument("--max-zoom", type=int, default=19)
    parser.add_argument("--output", type=Path, default=ROOT / "tiles")
    args = parser.parse_args()
    if args.min_zoom < 0 or args.max_zoom > 22 or args.min_zoom > args.max_zoom:
        parser.error("Rentang zoom harus 0 <= min-zoom <= max-zoom <= 22")
    features = json.loads(SOURCE.read_text(encoding="utf-8"))["features"]
    coords = []
    for feature in features:
        for _, line in paths(feature.get("geometry")):
            coords.extend((p[0], p[1]) for p in line)
    min_lon, max_lon = min(p[0] for p in coords), max(p[0] for p in coords)
    min_lat, max_lat = min(p[1] for p in coords), max(p[1] for p in coords)
    count = 0
    tile_index = {"scheme": "XYZ", "tile_size": TILE_SIZE, "zooms": {}}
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
    (args.output / "tile-index.json").write_text(json.dumps(tile_index, separators=(",", ":")), encoding="utf-8")
    print(f"{count} tiles PNG dibuat: z{args.min_zoom}–z{args.max_zoom} di {args.output}")
    print(f"Extent sumber: lon {min_lon:.6f}..{max_lon:.6f}, lat {min_lat:.6f}..{max_lat:.6f}")


if __name__ == "__main__":
    main()
