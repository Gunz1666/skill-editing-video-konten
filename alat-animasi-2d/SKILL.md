# Alat Animasi 2D

Synfig Studio 1.5.1 (paket Ubuntu noble `synfig 1.5.1+dfsg-3build7`, lisensi
GPL) sudah terinstall di VM ini, terverifikasi 28 Desember 2026. Pakai yang
sudah ada, jangan download ulang. Rive runtime juga ada, tapi editor `.riv`
butuh akun web, jadi Synfig yang dipakai untuk render headless.

## Cara pakai headless

```bash
synfig -q file.sif -o frame.png --time=0
```

File `.sif` adalah XML canvas dengan layer rectangle dan circle. View-box
untuk vertikal 540x960 adalah `-2.7 4.8 2.7 -4.8`. Urutan layer di file
dibalik dari urutan gambar: latar ditulis terakhir supaya tidak menutup tokoh.
Render sequence PNG, lalu gabung dengan ffmpeg `libx264` `yuv420p`.

## Generator dan contoh hasil

`buat_pose.py` membuat tokoh peci putih, rompi hijau, sarung kotak dalam lima
pose (duduk, berdiri, jatuh, berlutut, shalat) dengan hujan dan lampu jalan.
Frame buktinya ada di `bukti/pose-*.png` dan `bukti/contact-5-pose.jpg`;
animasi pendek hujan dengan pose berganti ada di
`~/workspace/your_files/konten-ig/alat-animasi-2d/animasi-synfig-contoh.mp4`.

Batas kualitasnya: tokoh masih bentuk geometri sederhana dari rectangle dan
circle, belum sehalus contoh motivasi.quran, dan pose jatuh masih kaku. Alatnya
terbukti jalan headless; tokoh yang lebih halus perlu digambar lebih detail di
Synfig Studio GUI atau dengan shape region melengkung, bukan cuma kotak dan
lingkaran.

## Daftar alat, dicek 28 Desember 2026

- Synfig Studio 1.5.1 terinstall, render headless terbukti.
- Pencil2D 0.6.6 terinstall 28 Desember 2026 dari apt Ubuntu. Verifikasi headless 28 Desember: export .pclx buatan sendiri macet tanpa file hasil, offscreen maupun Xvfb. GUI saja, belum terbukti render headless.
- Rive runtime @rive-app/canvas 2.61.0 terinstall, editor .riv butuh akun web.
- Blender 5.3.0 terinstall di folder skill 07-blender, bukan di PATH.
- Inkscape 1.2.2 terinstall 28 Desember 2026. Render headless TERBUKTI 28 Desember: SVG tokoh peci rompi sarung diexport PNG 540x960.
- Krita 5.2.2 terinstall 28 Desember 2026. Render headless TERBUKTI 28 Desember lewat xvfb-run: krita file.svg --export --export-filename out.png. Tanpa Xvfb gagal plugin xcb.
- Tahoma2D 1.6.3 terinstall 28 Desember 2026 dari deb resmi GitHub. tcomposer headless jalan dan tampil usage, tapi render scene .tnz buatan sendiri gagal Couldn't find the project walau TAHOMA2DROOT diisi. Belum terbukti render, GUI saja untuk sekarang.
- OpenToonz 1.8.0 terinstall 28 Desember 2026 lewat Flatpak user io.github.OpenToonz. Render headless GAGAL 28 Desember: flatpak run error Could not connect D-Bus sebagai root, binary tcomposer langsung segfault. GUI saja, belum terverifikasi.
- Bukti frame: ~/workspace/your_files/konten-ig/alat-animasi-2d/verifikasi-headless/ synfig.png inkscape.png krita.png contact-headless.jpg.

## Detail Files

- `~/workspace/custom-skills/alat-animasi-2d/buat_pose.py` — generator lima
  pose tokoh. Buka dengan `muse.read` saat membuat ulang atau mengubah pose.
- `~/workspace/custom-skills/alat-animasi-2d/bukti/` — frame PNG/SIF hasil
  render dan contact sheet lima pose. Buka saat memeriksa hasil visual.
- `~/workspace/your_files/konten-ig/alat-animasi-2d/animasi-synfig-contoh.mp4`
  — contoh animasi pendek hasil gabungan ffmpeg. Buka saat menilai hasil akhir.
