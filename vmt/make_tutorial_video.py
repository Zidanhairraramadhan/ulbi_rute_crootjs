"""Create a short Indonesian MP4 walkthrough for the VMT project."""
from pathlib import Path
import subprocess

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "tutorial-vmt.mp4"
W, H, FPS, SECONDS = 1280, 720, 24, 4
FONT = r"C:\Windows\Fonts\segoeui.ttf"
BOLD = r"C:\Windows\Fonts\segoeuib.ttf"

SCENES = [
    ("VECTOR MAP TILE ULBI", "Raster XYZ statis · GitHub Pages", "Peta kampus GeoJSON menjadi tile PNG 256 × 256."),
    ("1 · PILIH LOKASI", "Folder: /vmt/", "Jalur khusus supaya tidak bertabrakan dengan halaman rute utama."),
    ("2 · BANGUN PIRAMIDA", "python vmt/generate_tiles.py --min-zoom 14 --max-zoom 19", "Output: tiles/z/x/y.png · enam zoom · 36 tile untuk data sekarang."),
    ("3 · PAHAMI KOORDINAT", "z = zoom     x = kolom     y = baris", "XYZ Web Mercator · origin di kiri atas · tile 256 × 256 piksel."),
    ("4 · UJI DENGAN CURL", "curl -f -I http://localhost:8000/vmt/tiles/17/104703/68044.png", "Ulangi pada z14 dan z19; respons yang benar adalah 200 OK."),
    ("5 · TERBITKAN", "GitHub → Settings → Pages → branch main / root", "Buka /vmt/ · tile: /vmt/tiles/{z}/{x}/{y}.png"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def frame(index, title, command, detail):
    im = Image.new("RGB", (W, H), "#f5f7fa")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 210), fill="#102a43")
    d.text((72, 54), title, font=font(BOLD, 42), fill="white")
    d.text((74, 132), "Vector Map Tile · Tutorial singkat", font=font(FONT, 24), fill="#d5e2ee")
    d.rounded_rectangle((72, 278, 1208, 434), radius=18, fill="#172b3f")
    d.text((108, 326), command, font=font(BOLD, 27 if len(command) < 60 else 22), fill="#9ee7c1")
    d.text((78, 486), detail, font=font(FONT, 27 if len(detail) < 75 else 23), fill="#26384a")
    d.text((78, 628), "ULBI · GeoJSON → PNG XYZ → GitHub Pages", font=font(FONT, 19), fill="#607386")
    d.text((1165, 628), f"{index}/{len(SCENES)}", font=font(BOLD, 18), fill="#0878e8")
    return np.asarray(im)


def main():
    command = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
               "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(OUT)]
    proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    try:
        for i, scene in enumerate(SCENES, 1):
            pic = frame(i, *scene)
            for _ in range(FPS * SECONDS):
                proc.stdin.write(pic.tobytes())
        proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", "replace")
        if proc.wait() != 0:
            raise RuntimeError(err[-2500:])
    finally:
        if proc.poll() is None:
            proc.kill()
    print(f"Video tutorial dibuat: {OUT} ({len(SCENES) * SECONDS} detik)")


if __name__ == "__main__":
    main()
