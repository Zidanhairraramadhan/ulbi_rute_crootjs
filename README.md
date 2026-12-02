# Rute Kampus ULBI — CrootJS & Vector Map Tile (VMT)

Aplikasi peta statis kampus ULBI untuk GitHub Pages. Proyek ini memiliki dua fitur utama yang berjalan berdampingan tanpa saling bertabrakan:

1. **Rute Kampus (`/`)** — Pencarian rute antar gedung berbasis GeoJSON, CrootJS, SVG, dan algoritma Dijkstra.
2. **Vector Map Tile (`/vmt/`)** — Server tile raster statis skema piramida Web Mercator XYZ (`{z}/{x}/{y}.png`) dari data `ulbi.geojson`.

---

## Struktur File
- `index.html` — Halaman utama pencarian rute kampus.
- `app.js` — Pemrosesan `ulbi.geojson`, rendering peta SVG, dan perhitungan rute Dijkstra.
- `ulbi.geojson` — Data spasial gedung, titik, dan polyline jalan/lorong kampus ULBI.
- `vmt/index.html` — Penjelajah piramida tile XYZ interaktif (grid overlay, inspeksi klik tile, dan generator perintah `curl`).
- `vmt/generate_tiles.py` — Skrip Python (Pillow) dengan *2x supersampling* untuk memotong `ulbi.geojson` menjadi tile PNG `256×256` sebanyak rentang zoom yang diinginkan.
- `vmt/tiles/{z}/{x}/{y}.png` — Direktori hasil piramida tile (`z14`–`z19`, total 36 tile) dan `tile-index.json`.
- `NASKAH_VIDEO_TUTORIAL.md` — Naskah dokumentasi video tutorial pembuatan dan pengujian VMT.

---

## Menjalankan Secara Lokal

Karena browser membatasi `fetch()` pada protokol `file://`, jalankan server HTTP statis dari root repository:

```bash
python -m http.server 8000
```

Lalu buka:
- Halaman Rute: `http://localhost:8000/`
- Halaman VMT: `http://localhost:8000/vmt/`

---

## Membuat Ulang Piramida Tile (Zoom Kustom)

1. Pastikan Python 3 dan Pillow terpasang:
   ```bash
   python -m pip install Pillow
   ```
2. Jalankan generator dengan rentang zoom sesuai kebutuhan (contoh `z14` sampai `z19`):
   ```bash
   python vmt/generate_tiles.py --min-zoom 14 --max-zoom 19 --clean
   ```

### Ringkasan Piramida Tile Saat Ini (`z14`–`z19`)
| Zoom (`z`) | Grid (`X × Y`) | Jumlah Tile | Contoh Koordinat (`z/x/y`) |
|---|---|---|---|
| `14` | `1 × 1` | 1 | `14/13087/8505.png` |
| `15` | `1 × 1` | 1 | `15/26175/17011.png` |
| `16` | `1 × 1` | 1 | `16/52351/34022.png` |
| `17` | `2 × 2` | 4 | `17/104703/68044.png` |
| `18` | `3 × 3` | 9 | `18/209406/136089.png` |
| `19` | `4 × 5` | 20 | `19/418812/272178.png` |

---

## Pengujian Endpoint Tile dengan `curl`

### Uji Lokal (`localhost:8000`)
```bash
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "http://localhost:8000/vmt/tiles/14/13087/8505.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "http://localhost:8000/vmt/tiles/17/104703/68044.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "http://localhost:8000/vmt/tiles/18/209406/136089.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "http://localhost:8000/vmt/tiles/19/418812/272178.png"
```

### Uji GitHub Pages
```bash
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/14/13087/8505.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/17/104703/68044.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/18/209406/136089.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/19/418812/272178.png"
```

---

## Deploy ke GitHub Pages
1. Push seluruh file (termasuk `vmt/tiles/`) ke branch `main`.
2. Buka **Settings → Pages** di repository GitHub.
3. Pada **Build and deployment**, pilih **Deploy from a branch** → branch `main`, folder `/ (root)`, lalu **Save**.
4. Akses aplikasi utama di `https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/` dan server VMT di `https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/`.
