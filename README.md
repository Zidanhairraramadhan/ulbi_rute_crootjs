# Rute Kampus ULBI — CrootJS

Aplikasi peta statis untuk GitHub Pages. Menggunakan CrootJS untuk interaksi DOM, SVG untuk menggambar peta, dan algoritma Dijkstra sederhana untuk mencari jalur dari titik berangkat ke titik tujuan. Tidak memakai React, Leaflet, Google Maps SDK, atau framework frontend lain.

## File
- `index.html` — halaman utama dan tampilan.
- `app.js` — pemrosesan GeoJSON, gambar SVG, pemilihan asal/tujuan, dan perhitungan rute.
- `ulbi.geojson` — data GeoJSON yang diberikan pengguna, termasuk footprint gedung dan LineString jalan/lorong.

## Jalankan lokal
Karena browser membatasi `fetch()` dari file lokal, jalankan lewat server statis. Cara sederhana di VS Code: gunakan ekstensi Live Server lalu buka `index.html`.

## Deploy ke GitHub Pages
1. Buat repository GitHub baru, misalnya `ulbi-rute-crootjs`.
2. Upload ketiga file utama (`index.html`, `app.js`, `ulbi.geojson`) dan README.
3. Buka **Settings → Pages**.
4. Pada **Build and deployment**, pilih **Deploy from a branch**.
5. Pilih branch `main` dan folder `/ (root)`, lalu tekan **Save**.
6. Tunggu proses selesai; alamat Pages akan muncul di halaman Settings → Pages.

## Catatan akurasi
Rute hanya dihitung dari LineString jalan/lorong yang tersedia di GeoJSON yang diberikan. Data awal berisi sedikit polyline, bukan jaringan jalan kampus yang lengkap, sehingga beberapa rute bisa menjadi perkiraan atau berupa sambungan antarbagian. Untuk navigasi akurat, tambahkan polyline jalan yang saling terhubung dan verifikasi nama serta posisi gedung.

## Vector Map Tile (VMT)
Tambahan VMT ada di folder `vmt/`, sehingga tidak bentrok dengan halaman rute utama. GitHub Pages tidak menjalankan server dinamis; implementasi ini menyajikan PNG statis dengan URL XYZ `/vmt/tiles/{z}/{x}/{y}.png`.

1. Pasang Python 3 dan Pillow (`python -m pip install Pillow`).
2. Dari root repository, buat piramida zoom 14–19: `python vmt/generate_tiles.py --min-zoom 14 --max-zoom 19`.
3. Commit folder `vmt/` termasuk `tiles/` yang dihasilkan, lalu aktifkan GitHub Pages dari branch utama dan folder root.
4. Buka `https://<OWNER>.github.io/<REPO>/vmt/` untuk melihat tile. Untuk project Pages, prefix `<REPO>` diperlukan.

Generator membuat PNG 256×256 dari `ulbi.geojson` dengan koordinat Web Mercator XYZ. GeoJSON ini mencakup area kampus kecil, sehingga hasil saat ini 36 tile pada enam tingkat zoom. Tile bukan peta dasar nasional; di luar footprint data, belum ada tile. Skema `tiles/z/x/y.png` sesuai XYZ (origin kiri atas).

Contoh pengujian setelah deploy (ganti `<OWNER>` dan `<REPO>` dengan alamat repository):

```sh
curl -f -sS -o /dev/null -w "%{http_code} %{content_type}\n" "https://<OWNER>.github.io/<REPO>/vmt/tiles/14/13087/8505.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type}\n" "https://<OWNER>.github.io/<REPO>/vmt/tiles/17/104703/68044.png"
curl -f -sS -o /dev/null -w "%{http_code} %{content_type}\n" "https://<OWNER>.github.io/<REPO>/vmt/tiles/19/418811/272176.png"
```

Untuk uji lokal: `python -m http.server 8000` lalu jalankan permintaan yang sama dengan `http://localhost:8000/vmt/tiles/...`. Tersedia [video tutorial MP4](vmt/tutorial-vmt.mp4) dan [naskah/adegan tutorial](vmt/VIDEO-TUTORIAL.md).
