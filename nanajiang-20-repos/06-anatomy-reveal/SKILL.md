# anatomy-reveal

- **Nama skill:** anatomy-reveal
- **Sumber:** https://typingmind.com/skills/annnguyentt-anatomy-reveal
- **Repo GitHub:** https://github.com/annnguyentt/anatomy-reveal-skill
- **Publisher:** annnguyentt
- **Lisensi:** MIT
- **Status verifikasi:** ✅ TERINSTAL & TERVERIFIKASI EKSEKUSI 23 Nov 2026 — film contoh berhasil di-render sampai MP4 (lihat "Verifikasi 23 Nov 2026"). ImageMagick 7 kini TERINSTAL (portabel, lihat bawah).

## Verifikasi 23 Nov 2026 (RENDER JALAN ✅, film MP4 jadi)

- **Persetujuan:** eksplisit pengguna 23 Nov 2026 10:43 WIB ("Ya, lanjutkan install yang tertunda").
- **Yang dicek dulu di VM:** Chrome/Chromium TIDAK ada (`which chromium chromium-browser google-chrome google-chrome-stable` kosong), ImageMagick TIDAK ada (`magick`/`convert` tidak ditemukan), Node.js **v24.22.1** ✅, ffmpeg **8.1.2** ✅.
- **Chrome didapat via download binary (bukan apt):** `npx -y @puppeteer/browsers install chrome@stable` → **Google Chrome for Testing 158.0.8127.36**, di `~/tmp/chrome/linux-158.0.8127.36/chrome-linux64/chrome` (±413 MB), dipakai via `CHROME_PATH`. Berhasil, tidak perlu apt.
- **Proyek uji:** salinan `upstream/template/` ke `~/tmp/anatomy-test`, `npm install` → `puppeteer-core` **23.11.1** (85 paket, 22 detik).
- **Pipeline contoh espresso bawaan template (82 parts) — SEMUA BERHASIL:**
  - `node object/test-page.mjs --light` → `object/test-light.html` (637 KB).
  - `node object/build.mjs` (+ `--light`) → `object/figure.html` + `figure-light.html` (627 KB, 82 parts, 44 assemblies, ~1,4 detik).
  - `node motion/build.mjs --duration 3 --ratio 1:1` → `motion/motion.html` (645 KB, 1080×1080).
  - `node motion/render.mjs stills 0,1.5 out/stills` via Chrome headless → `t0.000.png` (1.041.810 byte, 1080×1080) + `t1.500.png` (188.816 byte), ~5 detik.
  - `node motion/render.mjs blur out/blur --step 10000 --most 1` → **124 frame PNG** dalam **68 detik**.
  - `node motion/encode.mjs out/blur out/film.mp4` → **`out/film.mp4`: 3.655.178 byte, 1080×1080, h264, 30 fps, durasi 4,13 detik** (ffprobe terverifikasi). Durasi jadi 4,13 detik, bukan 3 — timeline bawaan menambah outro.
- **ImageMagick 7 — ✅ TERINSTAL 23 Nov 2026 (portabel resmi, BUKAN apt):** Diagnosis: VM Ubuntu 24.04, `/etc/apt/sources.list.d/ubuntu.sources` isinya benar (azure + cogent, noble main/universe), tapi `/var/lib/apt/lists/` hanya berisi nodesource — daftar paket Ubuntu tidak pernah terunduh, itulah kenapa `apt-cache policy imagemagick` kosong dan `apt-get install` gagal "Unable to locate package". Jaringan ke arsip Ubuntu dan imagemagick.org sendiri jalan (curl HTTP 200). Jalan yang berhasil: arsip statis portabel resmi dari GitHub release ImageMagick **7.1.2-36** (16 Nov 2026), `ImageMagick-7.1.2-36-portable-Q16-HDRI-linux-x64.tar.xz` (12.869.884 byte, SHA-256 `72c8dd0268f824f621e1628737b79d8e80bc63a5d46a69950dabb13c5de80c91`, ukuran cocok persis dengan data rilis resmi), diekstrak ke `tools/imagemagick7/` di folder skill ini. **Binary:** `tools/imagemagick7/bin/magick` — `magick --version` → `ImageMagick 7.1.2-36 Q16-HDRI x86_64`, delegate built-in: png jpeg webp heic dll. **Tes blur (23 Nov 2026):** `magick -size 200x200 gradient:red-blue test-input.png` lalu `magick test-input.png -blur 0x8 test-blurred.png` → PNG 200×200 valid; tes checkerboard: `magick compare -metric RMSE` = 6202,48 (0,0946) — piksel benar-benar berubah, blur jalan. File tes ada di `tools/` (`test-input.png`, `test-blurred.png`, `test-checker*.png`). **Cara pakai:** panggil path lengkap `~/workspace/custom-skills/nanajiang-20-repos/06-anatomy-reveal/tools/imagemagick7/bin/magick ...`, atau tambah ke PATH: `export PATH="$PWD/tools/imagemagick7/bin:$PATH"`. Catatan: URL lama `download.imagemagick.org/.../binaries/magick` (AppImage) kini 404, dan AppImage tidak bisa jalan langsung di VM ini karena tidak ada `/dev/fuse` — arsip .tar.xz statis adalah jalur yang benar di sini. **Yang masih belum:** pipeline anatomy-reveal lengkap dengan jalur blur default (`--step 4 --most 40`) belum dijalankan ulang dengan magick ini — itu di luar tugas instalasi ini, tapi kini sudah memungkinkan.
- **Lokasi hasil uji:** `~/tmp/anatomy-test/` (proyek + `out/film.mp4`); Chrome di `~/tmp/chrome/`. Bukan di folder skill — folder skill tetap hanya berisi salinan repo.

## Deskripsi

Skill AI (format Agent Skills, Markdown biasa) yang membangun objek fisik apa pun
— produk, alat, furnitur, sepatu, jam, kendaraan, dan lain-lain — sebagai gambar
anatomi isometrik dari banyak bagian kecil berbentuk cembung (convex), gaya tinta
di atas kertas, lalu menghasilkan dua output:

1. **Halaman anatomi interaktif** — bisa diputar, diurai bagian-bagiannya, dan
   fitur yang bergerak bisa dicoba lewat tombol keyboard.
2. **Film reveal (MP4, 30 fps)** — default 10 detik, rasio 9:16 (1080x1920),
   bisa 4:5, 1:1, atau 16:9, durasi 3–60 detik. Objek masuk sambil berputar,
   kamera mendekat ke detail, satu fitur diperlihatkan bekerja, lalu objek
   meledak menjadi bagian-bagiannya dan kembali menyatu, dengan motion blur.

Objek dibangun dari dimensi asli (bukan menjiplak foto atau memakai model 3D
stok). Contoh bawaan: mesin espresso dual-boiler dengan grinder (82 bagian).
Input bisa berupa foto objek atau hanya nama objeknya.

## Cara instal

- **Di TypingMind:** buka Plugins → Skills → Install from GitHub, tempel URL
  folder skill GitHub di atas, lalu aktifkan skill di chat yang diinginkan.
- **Di agent lain yang membaca format SKILL.md:** salin folder skill ini ke
  direktori skills agent tersebut. Skill ini instruksi Markdown, bukan kode
  khusus provider, jadi bisa dipakai GPT, Claude, Gemini, Grok, atau model
  lokal — dengan API key sendiri.

## Cara pakai (ringkas)

Minta ke agent, contoh: "Buatkan video anatomy reveal Moka pot", atau kirim foto
sneaker dan minta "Bedah dan buatkan film reveal 10 detik". Alur kerja skill:
ukur objek dan kumpulkan fakta (dimensi mm, fitur, cara membuka), buat proyek
baru dari template bawaan, bangun geometri per bagian, buat halaman anatomi,
koreografi timeline film, lalu render dan encode menjadi MP4. Periksa frame
hasil render sebelum diserahkan.

## Kebutuhan sistem

Node.js 20+, browser Chrome/Chromium/Edge, ffmpeg, ImageMagick 7.

## File utama (tersimpan lokal)

- `upstream/` — salinan repo anatomy-reveal-skill (clone --depth 1, ±5,7 MB):
  `SKILL.md`, `README.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`,
  `references/` (inputs, look, object, objects, shots),
  `scripts/new-project.mjs`, `template/` (kit, object, motion), `demo/`.
- Total 34 file bawaan menurut halaman TypingMind.

## Catatan keamanan (penting)

Salinan repo ini sempat lolos pemeriksaan keamanan eksekusi: pemrosesan
lanjutan (menjalankan/menginstal/menguji isi repo, termasuk skrip template)
DIBLOKIR dan tidak dilakukan. Jadi: file tersimpan dan bisa dibaca, tapi
**belum ada satu pun perintah render/test yang dijalankan di VM ini** dan
skill ini belum terbukti jalan di sini. Lanjutan (uji scaffold + render contoh)
butuh persetujuan eksplisit pengguna setelah peninjauan.

## Yang masih butuh

- ImageMagick 7 bila mau jalur render default (motion blur penuh, `--step 4 --most 40`) — saat ini tidak ada di VM dan tidak bisa diinstal via apt (lihat "Verifikasi 23 Nov 2026"); workaround `--step 10000 --most 1` sudah terbukti jalan tanpa magick, tapi tanpa motion blur.
- API key model AI sendiri untuk membuat objek baru (skill ini hanya instruksi, tanpa API key).
