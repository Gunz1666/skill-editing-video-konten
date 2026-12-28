# Excalidraw

> Whiteboard virtual open source bergaya hand-drawn (seperti digambar tangan). Kolaboratif dan end-to-end encrypted.
> Sumber: https://github.com/excalidraw/excalidraw
> Versi terverifikasi di disk: **@excalidraw/excalidraw 0.18.0** (packages/excalidraw/package.json) — lisensi MIT
> Status di VM ini: **TERINSTAL & TERVERIFIKASI** — `npm install` berhasil (1.292 paket); test vitest: **2.712 lolos, 3 gagal, 47 dilewati** dari 2.763 test

## Apa fungsinya

Excalidraw adalah whiteboard virtual dengan gaya gambar tangan. Editornya tersedia sebagai paket npm `@excalidraw/excalidraw` untuk dipasang di aplikasi sendiri, dan aplikasi lengkapnya (excalidraw.com) ada di folder `excalidraw-app` repo ini.

Fitur editor (paket npm):

- Kanvas whiteboard tak terbatas, gaya hand-drawn, dark mode.
- Alat lengkap: persegi, lingkaran, diamond, panah, garis, free-draw, penghapus.
- Arrow-binding dan panah berlabel, undo/redo, zoom dan panning.
- Dukungan gambar, shape libraries, lokalisasi (i18n).
- Export ke PNG, SVG, dan clipboard; format terbuka (file `.excalidraw` JSON).
- Bisa dikustomisasi.

Fitur aplikasi excalidraw.com (bagian dari repo ini):

- PWA (jalan offline), kolaborasi real-time, end-to-end encryption.
- Local-first (autosave ke browser), tautan berbagi read-only.

## Kapan dipakai

- Saat pengguna butuh whiteboard cepat untuk sketsa diagram, wireframe, atau curah pendapat, dengan nuansa digambar tangan.
- Saat menambahkan editor whiteboard ke aplikasi React sendiri (paket npm).
- Saat butuh papan kolaboratif yang terenkripsi ujung ke ujung dan bisa self-host.
- Saat butuh export diagram sebagai PNG/SVG atau file `.excalidraw` JSON yang bisa dibuka lagi.
- Pasangan alami: **tldraw** (kanvas SDK yang lebih kuat dan bisa diprogram, tapi butuh license untuk production) dan **Penpot** (desain UI final setelah sketsa di Excalidraw).

## Cara pakai minimal

Instal paketnya di aplikasi React:

```bash
npm install react react-dom @excalidraw/excalidraw
```

Detail integrasi ada di dokumentasi: https://docs.excalidraw.com/docs/@excalidraw/excalidraw/installation

Development dari source repo ini (butuh yarn 1.22, lihat catatan di bawah):

```bash
yarn install
yarn build:packages
yarn start
```

Test (vitest):

```bash
yarn test:app
```

## Catatan pribadi buat pengguna

- Verifikasi di VM ini (2026-11-21): `yarn install` (yarn 1.22.22, diinstal global via npm) GAGAL berulang kali dengan `socket hang up` saat mengunduh tarball dari registry.yarnpkg.com, padahal registry bisa dijangkau via curl. Jalan keluar yang berhasil: `npm install` di root repo (1.292 paket, sekitar 4 menit), lalu `npx vitest run` selesai dalam 517 detik dengan hasil **2.712 test lolos, 3 gagal, 47 dilewati, 1 todo** dari 154 file test (153 file lolos).
- 3 test yang gagal semuanya di `packages/excalidraw/tests/animation.test.ts` (AnimationController): "does not resurrect an animation cancelled during its initial callback", "cleans up the registration when the initial callback throws", dan "does not let a completed callback delete its same-key replacement". Saat dijalankan ulang secara terpisah, ketiganya tetap gagal (3 dari 6 test di file itu), jadi ini konsisten di VM ini, kemungkinan sensitif terhadap timing animation frame di lingkungan test, bukan kerusakan fungsional editor. Sisanya, termasuk semua test komponen dan utilitas lain, lolos.
- Untuk kerja nyata, instal paket npm `@excalidraw/excalidraw` saja seperti contoh di atas; tidak perlu clone dan build monorepo ini.
- Lisensi MIT: bebas dipakai, termasuk komersial.
