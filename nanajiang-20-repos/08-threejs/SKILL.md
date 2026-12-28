# Three.js

- **Nama:** three.js
- **Sumber:** https://github.com/mrdoob/three.js
- **Situs/dokumen:** https://threejs.org (contoh, docs, manual)
- **Lisensi:** MIT
- **Status verifikasi:** DOKUMENTASI SAJA — clone & uji npm DIBLOKIR
  (lihat "Catatan keamanan" di bawah). Repo belum ada di folder ini.

## Deskripsi

Three.js adalah library JavaScript 3D untuk browser (WebGL/WebGPU, plus
renderer SVG dan CSS3D sebagai addon). Tujuan proyek: library 3D yang mudah
dipakai, ringan, lintas browser, dan serbaguna. Repo publik sejak 2010,
±119 ribu star, ±48 ribu commit (per 23 Nov 2026). Dipakai untuk scene 3D
dan pergerakan kamera di web.

## Cara pakai (ringkas)

Pasang paket `three` dari npm ke proyek web, lalu di kode: impor library,
buat scene, kamera perspektif, dan renderer WebGL; tambahkan objek (mis.
mesh kubus dengan geometri + material) ke scene; lalu jalankan loop animasi
yang memutar objek dan me-render scene dari kamera setiap frame. Dokumentasi
dan contoh lengkap ada di threejs.org. Catatan upstream: clone repo lengkap
dengan seluruh histori bisa ±2 GB — gunakan clone dangkal (`--depth 1`)
bila hanya butuh source terbaru.

## File utama (tersimpan lokal)

- **Belum ada.** Folder `08-threejs/` masih kosong: clone `--depth 1` sempat
  berjalan lalu dihentikan di tengah sebelum selesai.

## Catatan keamanan (penting)

Proses clone dihentikan karena hasil eksekusi terkait batch ini gagal
pemeriksaan keamanan eksekusi (execution-risk check). Sesuai aturan keamanan,
tidak dilakukan lagi clone, instal npm, maupun test hello-world di VM ini
untuk repo ini. Verifikasi nyata (npm install + scene hello-world) masih
tertunda.

## Yang masih butuh

- **Persetujuan eksplisit pengguna** untuk mengulang clone `--depth 1` dan
  uji `npm install three` + hello-world scene di folder test kecil.
- Node.js/npm sudah tersedia di VM (Node v24.22.1, npm 10.9.4 — tercek
  23 Nov 2026), jadi sisi tooling sudah siap.
- Tidak butuh API key.

## Verifikasi 23 Nov 2026

- **Paket npm `three`: TERINSTAL & TERVERIFIKASI.** Proyek uji `test-js/` (`npm init -y`, `type: module`): `npm install three` → **three@0.187.0**. Test `node test.mjs`: `import * as THREE from 'three'` → `three REVISION: 187`, `Scene: function`, `WebGLRenderer: function`, exit 0. Node v24.22.1, npm 10.9.4, TMPDIR=~/tmp.
- **Clone upstream: TERINSTAL & TERVERIFIKASI (update).** `git clone --depth 1 https://github.com/mrdoob/three.js 08-threejs/upstream` selesai dengan exit 0 setelah ±12 menit (lambat, pack besar; sempat dilaporkan "belum selesai" saat laporan pertama karena proses masih berjalan, lalu selesai sendiri). Hasil: **937 MB, 6.100 file** (`src/`, `build/`, `examples/`, `docs/`, `editor/`, `test/`). Versi upstream: **package.json 0.187.0**, branch `dev`, commit `57c4530` ("Updated builds."). Test import langsung dari upstream: `import * as THREE from './build/three.module.js'` → `REVISION: 188dev`, `Scene: function`, exit 0 (REVISION 188dev = dev branch, selangkah di depan npm 0.187.0/REVISION 187 — wajar).
- Status lama "DOKUMENTASI SAJA — clone & uji npm DIBLOKIR" sudah tidak berlaku untuk uji npm: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB ("Ya, lanjutkan install yang tertunda").
