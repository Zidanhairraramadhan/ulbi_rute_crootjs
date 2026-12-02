# Naskah Video Tutorial: Pembuatan & Pengujian Vector Map Tile (VMT) Piramida XYZ di GitHub Pages

Dokumen ini adalah naskah lengkap (voice-over + panduan visual layar) untuk membuat video tutorial dokumentasi tugas **Vector Map Tile (VMT)** pada proyek `ulbi_rute_crootjs`.

- **Durasi estimasi:** 4–6 menit
- **Format:** Screen recording + voice-over (OBS Studio / Loom / CapCut)
- **Repository:** `https://github.com/Zidanhairraramadhan/ulbi_rute_crootjs`

---

## Adegan 1 — Pembukaan & Tujuan Tugas (0:00 – 0:40)

**[Visual Layar]**
Tampilkan halaman utama aplikasi (`https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/`) di browser, lalu arahkan kursor ke tombol **"Vector Map Tile (VMT)"**.

**[Voice-Over]**
> "Halo semuanya, pada video kali ini kita akan membahas cara membuat dan meng-hosting server **Vector Map Tile (VMT)** statis menggunakan skema piramida **XYZ** di GitHub Pages tanpa bertabrakan dengan halaman utama aplikasi rute kampus ULBI."
>
> "Secara garis besar, ada empat hal yang akan kita lakukan:
> 1. Memotong data spasial `ulbi.geojson` menjadi gambar tile raster berukuran `256x256` piksel untuk beberapa level zoom.
> 2. Menyusun hasil potongan ke dalam struktur folder piramida `z/x/y.png`.
> 3. Menempatkan server VMT di subdirektori `/vmt/` pada GitHub Pages agar tidak bentrok dengan halaman utama `/`.
> 4. Melakukan pengujian endpoint tile menggunakan perintah `curl` dengan koordinat `z, x, y` yang berbeda-beda."

---

## Adegan 2 — Struktur Folder & Lokasi Tanpa Tabrakan (0:40 – 1:25)

**[Visual Layar]**
Buka VS Code / File Explorer, tunjukkan struktur direktori proyek:
- `index.html`, `app.js`, `ulbi.geojson` di root (`/`)
- `vmt/index.html`, `vmt/generate_tiles.py`, `vmt/tiles/{z}/{x}/{y}.png` di folder `vmt/`

**[Voice-Over]**
> "Agar server VMT tidak bertabrakan dengan aplikasi pencarian rute yang sudah ada di root repository, kita menempatkan seluruh modul VMT di dalam folder khusus bernama `vmt/`."
>
> "Dengan struktur ini, halaman utama tetap bisa diakses di `/`, sementara halaman penjelajah VMT diakses di `/vmt/`, dan setiap potongan tile dapat diambil melalui URL `/vmt/tiles/{z}/{x}/{y}.png`."

---

## Adegan 3 — Cara Kerja Skrip Piramida XYZ (`vmt/generate_tiles.py`) (1:25 – 2:35)

**[Visual Layar]**
Buka file `vmt/generate_tiles.py`, sorot fungsi `lonlat_to_pixel`, `render_tile`, dan `main`.

**[Voice-Over]**
> "Sekarang kita lihat skrip generator `vmt/generate_tiles.py` yang dibuat menggunakan Python dan library Pillow."
>
> "Pertama, fungsi `lonlat_to_pixel` mengonversi koordinat bujur dan lintang (`lon, lat`) dari `ulbi.geojson` ke koordinat piksel Web Mercator sesuai tingkat zoom `z`. Di sini jumlah tile per sumbu adalah `2^z`, dan setiap tile berukuran `256x256` piksel."
>
> "Kedua, pada fungsi `render_tile`, kita menggunakan teknik *2x supersampling* agar garis jalan, bayangan gedung, dan poligon bangunan terlihat halus (*antialiased*)."
>
> "Ketiga, skrip melakukan iterasi dari `min-zoom` 14 sampai `max-zoom` 19, lalu menyimpan setiap gambar ke path `vmt/tiles/{z}/{x}/{y}.png` beserta file `tile-index.json` yang mencatat daftar koordinat tile."

---

## Adegan 4 — Menjalankan Generator Tile di Terminal (2:35 – 3:15)

**[Visual Layar]**
Buka terminal di root folder repository, jalankan perintah:
```bash
python vmt/generate_tiles.py --min-zoom 14 --max-zoom 19 --clean
```
Tunjukkan output terminal (`36 tiles PNG dibuat: z14-z19...`) lalu buka folder `vmt/tiles/` untuk memperlihatkan folder `14`, `15`, `16`, `17`, `18`, `19` beserta subfolder `x` dan file `y.png`.

**[Voice-Over]**
> "Mari kita jalankan generatornya di terminal dengan rentang zoom 14 hingga 19. Jika ingin lebih banyak atau lebih sedikit level zoom, kita cukup mengubah argumen `--min-zoom` dan `--max-zoom`."
>
> "Bisa kita lihat, skrip menghasilkan **36 tile PNG** yang tersusun rapi seperti piramida:
> - Zoom 14, 15, dan 16 masing-masing memiliki 1 tile (`1×1`),
> - Zoom 17 memiliki 4 tile (`2×2`),
> - Zoom 18 memiliki 9 tile (`3×3`),
> - Zoom 19 memiliki 20 tile (`4×5`)."

---

## Adegan 5 — Tampilan Web VMT & Piramida Interaktif (3:15 – 4:05)

**[Visual Layar]**
Jalankan server lokal (`python -m http.server 8000`) atau buka GitHub Pages `/vmt/` di browser.
1. Geser slider zoom dari `z14` ke `z19`.
2. Aktifkan/nonaktifkan centang **Grid XYZ**.
3. Klik salah satu sel tile pada kanvas untuk memperlihatkan perubahan koordinat `z, x, y` dan URL endpoint-nya.

**[Voice-Over]**
> "Ini adalah tampilan web penjelajah VMT di `/vmt/`. Kita bisa menggeser tingkat zoom dari `z14` sampai `z19` untuk melihat bagaimana satu area kampus terpecah menjadi semakin banyak tile seiring bertambahnya zoom."
>
> "Saat kita mengaktifkan **Grid XYZ** dan mengklik salah satu kotak tile, informasi koordinat `(z, x, y)` serta URL lengkap dan perintah `curl`-nya langsung muncul dan siap disalin."

---

## Adegan 6 — Pengujian Endpoint Tile dengan `curl` (4:05 – 5:05)

**[Visual Layar]**
Buka terminal, jalankan 4 perintah `curl` dengan angka `z`, `x`, `y` yang berbeda (dan 1 contoh uji koordinat di luar area untuk membuktikan `404`):

```bash
# Uji Zoom 14
curl -f -sS -o /dev/null -w "z14 -> HTTP %{http_code} | %{content_type} | %{size_download} bytes\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/14/13087/8505.png"

# Uji Zoom 17
curl -f -sS -o /dev/null -w "z17 -> HTTP %{http_code} | %{content_type} | %{size_download} bytes\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/17/104703/68044.png"

# Uji Zoom 18
curl -f -sS -o /dev/null -w "z18 -> HTTP %{http_code} | %{content_type} | %{size_download} bytes\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/18/209406/136089.png"

# Uji Zoom 19
curl -f -sS -o /dev/null -w "z19 -> HTTP %{http_code} | %{content_type} | %{size_download} bytes\n" "https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/19/418812/272178.png"
```

**[Voice-Over]**
> "Selanjutnya kita lakukan pengujian langsung menggunakan `curl` dengan beberapa kombinasi angka `z, x, y` yang berbeda."
>
> "Dari hasil terminal terlihat bahwa setiap request ke `14/13087/8505.png`, `17/104703/68044.png`, `18/209406/136089.png`, dan `19/418812/272178.png` mengembalikan status **HTTP 200** dengan tipe konten **`image/png`**."

---

## Adegan 7 — Deploy ke GitHub Pages & Penutup (5:05 – 5:45)

**[Visual Layar]**
Tampilkan `git push origin main` dan halaman **Settings → Pages** pada repository GitHub (`Branch: main`, folder `/ (root)`).

**[Voice-Over]**
> "Setelah semua file di-commit dan di-push ke branch `main` di GitHub, kita aktifkan GitHub Pages melalui menu **Settings → Pages** dengan sumber branch `main` dan folder `/ (root)`."
>
> "Dengan begitu, server Vector Map Tile kita sudah aktif secara publik di GitHub Pages dan siap digunakan. Sekian tutorial kali ini, terima kasih!"
