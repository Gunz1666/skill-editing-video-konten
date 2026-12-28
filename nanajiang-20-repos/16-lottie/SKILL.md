# Lottie (lottie-web) — Skill

> Sumber: https://github.com/airbnb/lottie-web
> Lisensi: **MIT** (Copyright (c) 2015 Bodymovin)
> Versi di folder ini: **5.13.0** (`package.json`)
> Status: **DOKUMENTASI SAJA (clone tersimpan, verifikasi npm TERTUNDA)** — 2026-11-23, lihat "Status verifikasi".

## Apa fungsinya

Lottie memutar animasi vektor ringan (JSON hasil export Adobe After Effects via plugin Bodymovin) di web — tanpa video, ukuran kecil, bisa diskalakan tanpa pecah. Dipakai untuk animasi logo, ikon bergerak, dan elemen motion di web Mra News / landing page Mra.

## Status verifikasi — BACA DULU

- Clone `--depth 1` dari GitHub **berhasil** (2026-11-23): folder berisi `build/player/` (`lottie.js`, `lottie.min.js`, `lottie_canvas.js`, dll.), `README.md`, `LICENSE.md`, `docs/`, `demo/`.
- **Verifikasi npm TIDAK dilakukan**: perintah instalasi/pengujian isi clone ini gagal melewati pemeriksaan risiko eksekusi runtime, jadi `npm install` + test import **sengaja tidak dijalankan**. Butuh persetujuan eksplisit pengguna / parent agent sebelum menjalankan `npm install` di folder ini.
- Yang sudah dicek tanpa eksekusi: isi `README.md` (deskripsi + cara instal plugin Bodymovin), `LICENSE.md` (MIT), `package.json` (versi 5.13.0), daftar file `build/player/`.

## Cara pakai (setelah verifikasi npm disetujui)

```bash
# Opsi A — via npm (butuh persetujuan, lihat di atas)
mkdir lottie-test && cd lottie-test
npm init -y
npm install lottie-web
node -e "const lottie = require('lottie-web'); console.log(typeof lottie.loadAnimation)"
```

```html
<!-- Opsi B — langsung pakai file build yang sudah ada di folder ini -->
<script src="16-lottie/build/player/lottie.min.js"></script>
<div id="anim"></div>
<script>
  lottie.loadAnimation({
    container: document.getElementById('anim'),
    renderer: 'svg',
    loop: true,
    autoplay: true,
    path: 'animasi.json'   // JSON export Bodymovin dari After Effects
  });
</script>
```

Renderer: `svg` (default, paling tajam), `canvas`, atau `html`. File animasi JSON dibuat di After Effects dengan plugin Bodymovin (https://aescripts.com/bodymovin/) — bukan dibuat dengan kode.

## File di folder ini

- `build/player/lottie.min.js` — player siap pakai (tanpa instalasi npm).
- `README.md`, `LICENSE.md`, `docs/`, `demo/`, `gifs/` — dokumentasi & contoh upstream.

## Masih butuh

- Persetujuan untuk menjalankan `npm install lottie-web` + test import di folder test kecil (tertunda karena pemeriksaan risiko eksekusi).
- File animasi `.json` Bodymovin (dibuat pengguna/desainer di After Effects) untuk pemakaian nyata.

## Verifikasi 23 Nov 2026

- **Paket npm: TERINSTAL, import Node TERBATAS (browser-only).** Proyek uji `test-js/`: `npm install lottie-web` → **lottie-web@5.13.0**. Test `node test.mjs`: `import lottie from 'lottie-web'` berhasil di-load tanpa crash, TAPI `lottie.loadAnimation` = `undefined` dan `Object.keys(lottie)` = `[]` — karena `lottie-web` adalah player browser (UMD, `main: ./build/player/lottie.js`, butuh `window`/`document`); di Node polos tidak ada `loadAnimation`. Bukti player lengkap: `node_modules/lottie-web/build/player/lottie.min.js` (299 KB) mengandung `loadAnimation`, dan folder clone 16-lottie sudah punya `build/player/lottie.min.js` yang sama. Jadi: instalasi npm terverifikasi, pemutaran animasi nyata HANYA bisa diuji di browser (bukan di Node) — belum diuji di browser.
- Status lama "DOKUMENTASI SAJA, verifikasi npm TERTUNDA" sudah tidak berlaku untuk instalasi: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.

## Verifikasi 24 Nov 2026 (read-only, tanpa instal ulang)

- **Registry npm:** `npm view lottie-web version` → **5.13.0** (sama dengan versi clone), tarball `https://registry.npmjs.org/lottie-web/-/lottie-web-5.13.0.tgz` tersedia. Paket masih bisa diinstal dari npm.
- **File player lokal:** `build/player/lottie.min.js` ada (305.704 B) dan mengandung `loadAnimation` — siap pakai langsung di browser tanpa npm (Opsi B di atas).
- **Tidak diulang hari ini:** `npm install` + test import tidak dijalankan ulang — verifikasi instalasi 23 Nov 2026 di atas tetap berlaku sebagai bukti terakhir. Pemutaran animasi nyata tetap hanya bisa diuji di browser (bukan Node).
