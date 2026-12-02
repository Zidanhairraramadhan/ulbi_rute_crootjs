# Materi video tutorial (narasi + adegan)

Durasi sasaran: 2–3 menit. Rekam layar terminal dan browser; narasi di bawah dapat dibacakan. Mulai rekaman setelah tile dibuat.

1. **Pembuka (0:00–0:15)** — Tampilkan folder `vmt/`. Narasi: “Kita membuat layanan raster tile kampus ULBI. GitHub Pages adalah hosting statis, jadi endpoint-nya adalah berkas PNG yang sudah dibuat, bukan server proses yang berjalan.”
2. **Piramida tile (0:15–0:45)** — Perlihatkan `tiles/14/13087/8505.png`, `tiles/17/104703/68044.png`, dan `tiles/19/418811/272176.png`. Narasi: “Setiap tile berukuran 256 kali 256 piksel. Susunan z/x/y mengikuti XYZ Web Mercator; zoom yang lebih besar memberi detail lebih tinggi.”
3. **Bangun tile (0:45–1:20)** — Jalankan `python vmt/generate_tiles.py --min-zoom 14 --max-zoom 19`. Narasi: “Generator membaca `ulbi.geojson`, merasterisasi garis jalan dan poligon bangunan, lalu menyimpan hanya tile yang mencakup area data.”
4. **Uji curl (1:20–1:55)** — Jalankan tiga permintaan pada README. Narasi: “Kita cek tiga tingkat zoom berbeda. Respons 200 dan tipe konten image/png memastikan tile raster dapat diambil.”
5. **GitHub Pages (1:55–2:30)** — Buka Settings → Pages dan tunjukkan folder sumber root. Narasi: “Publikasikan isi repositori dari branch utama. Halaman pemilih tile berada di `/vmt/`, sedangkan pola URL data adalah `/vmt/tiles/{z}/{x}/{y}.png`.”

## Pemeriksaan sebelum rekaman

- Generator berjalan dan menghasilkan 36 PNG untuk GeoJSON saat ini.
- Tile yang dipakai dalam demo ada pada zoom 14, 17, dan 19.
- Ubah `<OWNER>` dan `<REPO>` pada URL `curl` di README setelah alamat Pages diketahui.
