# Naskah Video Tutorial: Aplikasi Android MapLibre + Landing Page CrootJS + GitHub Workflow Auto-Tag & Release APK

Dokumen ini adalah naskah lengkap (*voice-over* + panduan visual layar) untuk membuat video tutorial praktikum **MapLibre Native Android**, **Landing Page CrootJS**, dan **GitHub Actions Auto-Tag & Release APK**.

- **Durasi estimasi:** 5–7 menit
- **Repository:** `https://github.com/Zidanhairraramadhan/ulbi_rute_crootjs`

---

## Adegan 1 — Pembukaan & Arsitektur Proyek (0:00 – 0:45)

**[Visual Layar]**
Tampilkan repository GitHub `Zidanhairraramadhan/ulbi_rute_crootjs` dan struktur foldernya:
- `android-app/` (Source code Android MapLibre Native)
- `.github/workflows/release.yml` (Workflow autotag & release APK)
- `android/` (Landing page aplikasi Android dengan `croot.js`)

**[Voice-Over]**
> "Halo semuanya, pada praktikum kali ini kita akan membangun **Aplikasi Android ULBI Maps** menggunakan **MapLibre Native Android SDK**, membuat **Landing Page** aplikasi Android dengan **CrootJS** di GitHub Pages, serta mengonfigurasi **GitHub Workflow** agar otomatis membuat **Git Tag** dan **Release APK** setiap kali kita melakukan `git push`."

---

## Adegan 2 — Aplikasi Android MapLibre Native (`android-app/`) (0:45 – 2:00)

**[Visual Layar]**
Buka `android-app/app/build.gradle.kts` dan sorot dependensi `org.maplibre.gl:android-sdk:12.3.1`, lalu buka `android-app/app/src/main/java/id/ac/ulbi/maps/MainActivity.kt`.

**[Voice-Over]**
> "Di dalam folder `android-app/`, kita menggunakan **MapLibre Native Android SDK** versi `12.3.1` pada `build.gradle.kts`."
>
> "Pada `MainActivity.kt`, kita menginisialisasi `MapLibre.getInstance(this)`, lalu memuat *style JSON* yang menggabungkan basemap OpenStreetMap dengan layer **Vector Map Tile (VMT)** kampus ULBI dari URL GitHub Pages kita: `/vmt/tiles/{z}/{x}/{y}.png`."
>
> "Aplikasi juga dilengkapi switch untuk menyalakan/mematikan overlay VMT dan tombol untuk memusatkan kamera ke koordinat Kampus ULBI."

---

## Adegan 3 — GitHub Workflow Auto-Tag & Release APK (`.github/workflows/release.yml`) (2:00 – 3:30)

**[Visual Layar]**
Buka `.github/workflows/release.yml`, sorot bagian `on: push: branches: [main]`, `Determine Next Semantic Tag`, `Prepare Signing Keystore`, `gradle assembleRelease`, dan `gh release create`.

**[Voice-Over]**
> "Selanjutnya kita lihat file `.github/workflows/release.yml`. Workflow ini berjalan otomatis setiap ada `push` ke branch `main`."
>
> "Alur kerjanya terdiri dari lima langkah utama:
> 1. **Auto-Tag Semantic Versioning**: Mengecek tag `v*` terakhir di repository lalu menaikkan versi secara otomatis (`v1.0.0`, `v1.0.1`, dst.) dan mendorong tag tersebut ke GitHub.
> 2. **Setup JDK 17 & Gradle**: Menyiapkan environment build Android di runner `ubuntu-latest`.
> 3. **Signing Keystore**: Menggunakan GitHub Secrets jika tersedia, atau membuat keystore rilis otomatis di CI agar APK tetap ter-sign dengan valid.
> 4. **Build Release APK**: Menjalankan `gradle assembleRelease` untuk menghasilkan file APK.
> 5. **GitHub Release**: Membuat halaman Release baru sesuai tag dan melampirkan file `ulbi-maps-<tag>.apk` serta `ulbi-maps.apk` agar URL `releases/latest/download/ulbi-maps.apk` selalu menunjuk ke versi terbaru."

---

## Adegan 4 — Landing Page Aplikasi Android dengan CrootJS (`android/`) (3:30 – 4:30)

**[Visual Layar]**
Buka `android/index.html` dan `android/app.js`, sorot import `crootjs/lib` (`setInner`, `onClick`) dan fungsi `loadLatestRelease()`. Lalu tampilkan halaman live `https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/android/` di browser.

**[Voice-Over]**
> "Untuk distribusi aplikasi kepada pengguna, kita membuat landing page di folder `android/` menggunakan library **CrootJS**."
>
> "Skrip `android/app.js` menggunakan `setInner` dan `onClick` dari CrootJS untuk mengambil informasi rilis terbaru dari GitHub Releases API secara otomatis—menampilkan nomor versi, ukuran file APK, tanggal rilis, serta tombol **Unduh APK Terbaru**."

---

## Adegan 5 — Uji Push, Cek GitHub Actions & Hasil Release APK (4:30 – 5:45)

**[Visual Layar]**
1. Jalankan `git push origin main` di terminal.
2. Buka tab **Actions** di GitHub (`https://github.com/Zidanhairraramadhan/ulbi_rute_crootjs/actions`) dan tunjukkan workflow **Build and Release Android APK** berjalan hingga hijau (centang).
3. Buka tab **Releases** (`https://github.com/Zidanhairraramadhan/ulbi_rute_crootjs/releases`), tunjukkan tag `v1.0.0` dan aset `ulbi-maps.apk` berhasil terlampir.
4. Buka kembali halaman `/android/` di GitHub Pages dan klik tombol **Unduh APK Terbaru** untuk membuktikan file APK langsung terunduh.

**[Voice-Over]**
> "Setelah kita lakukan `git push origin main`, tab **Actions** di GitHub langsung menjalankan build Android secara otomatis. Ketika selesai, tag rilis dan file `ulbi-maps.apk` langsung muncul di halaman **Releases** dan siap diunduh melalui landing page `/android/`."
>
> "Sekian tutorial praktikum kali ini, semoga bermanfaat dan terima kasih!"
