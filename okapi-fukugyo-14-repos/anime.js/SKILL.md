---
name: anime.js
description: Anime.js v4 — mesin animasi JavaScript ringan dan serbaguna untuk CSS, SVG, DOM, dan objek JS — timeline, stagger, spring, draggable, dan adaptor Three.js. Pakai saat butuh animasi web halus dengan API sederhana tanpa framework.
---

# anime.js — Mesin Animasi JavaScript

- **Sumber:** https://github.com/juliangarnier/anime
- **Dokumentasi:** https://animejs.com/documentation (panduan migrasi v3 → v4: https://github.com/juliangarnier/anime/wiki/Migrating-from-v3-to-v4)
- **Versi clone:** 4.5.0 — clone `--depth 1`, 24 Nov 2026
- **Lisensi:** MIT
- **Status verifikasi:** TERVERIFIKASI 24 Nov 2026 — animejs 4.5.0 (npm), test Node OK (lihat bukti di bawah)

## Deskripsi

Anime.js adalah library animasi JavaScript yang cepat, ringan, dan serbaguna dengan API sederhana namun kuat. Animasikan properti CSS, SVG, atribut DOM, dan objek JavaScript biasa. V4 memakai ES module dengan named export (`animate`, `createTimeline`, `stagger`, dll.) — API ini BERBEDA dari v3, jadi contoh v3 lama tidak bisa ditempel mentah-mentah.

Modul utama (semua bisa diimpor terpisah dari `animejs`):
- `animate` — animasi tunggal; `createTimeline` — rangkaian animasi berurutan
- `createAnimatable` — nilai yang bisa dianimasikan imperatif (mis. ikut mouse)
- `createDraggable` — seret elemen dengan fisika; `createScope` — cakup animasi per komponen
- `createEngine` — mesin kustom; `stagger` — jeda berurutan antar target
- `easings` — easing lengkap termasuk `spring`, `cubic-bezier`, `steps`, `linear`
- `svg` — animasi path SVG (mis. `morphTo`, gambar garis); `text` — split teks per huruf/kata/baris
- `waapi` — jembatan ke Web Animations API; `adapters/three` — animasi objek Three.js

## Cara pakai singkat

```bash
npm install animejs
# atau CDN: https://cdn.jsdelivr.net/npm/animejs@4/dist/bundles/anime.umd.min.js
```

```javascript
import { animate, stagger } from 'animejs';

animate('.square', {
  x: 320,
  rotate: { from: -180 },
  duration: 1250,
  delay: stagger(65, { from: 'center' }),
  ease: 'inOutQuint',
  loop: true,
  alternate: true
});

// Timeline:
import { createTimeline } from 'animejs';
const tl = createTimeline({ defaults: { duration: 750 } });
tl.add('.a', { x: 100 }).add('.b', { opacity: 1 }, '<');
```

## Isi folder (10 MB)

- `README.md`, `package.json`, `LICENSE.md`
- `src/` — source; `dist/` — build siap pakai (ESM, CJS, UMD); `examples/` — contoh; `tests/` — suite test

## Kapan dipakai

- Animasi UI web (masuk/keluar elemen, hover, transisi halaman) tanpa framework berat.
- Motion graphics berbasis DOM/SVG untuk konten Mra News / TikTok (dieksport ke video via Remotion atau direkam).
- Animasi objek Three.js lewat adaptor resmi.

## Batasan

- V4 tidak kompatibel penuh dengan v3 — baca panduan migrasi sebelum memakai tutorial v3.
- Butuh DOM/browser untuk target CSS/SVG; animasi objek JS polos bisa jalan di Node.
- Peer `three` (>= 0.150.0) hanya diperlukan bila memakai adaptor Three.js.

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 10 MB, README + source + build `dist/` lengkap tersimpan, folder `.git` sudah dihapus.
- **TERVERIFIKASI 24 Nov 2026** (setelah persetujuan eksplisit pengguna 24 Nov 14:41 WIB atas cek risiko eksekusi): `npm install animejs` di folder test terpisah (`animejs-test/`, bukan dari dalam isi clone) → **animejs 4.5.0**. Test `animejs-test/test.mjs` di Node v24.22.1: `animate()` pada objek polos `{x:0, opacity:0}` → `{x:320, opacity:1}` ("TEST1 OK"); `createTimeline` + `stagger` pada 3 objek → `[100,100,100]` ("TEST2 OK"); output akhir "ANIMEJS OK". Tidak butuh API key; gratis, MIT.

## Satu kalimat

Animasikan apa pun di web dengan `npm install animejs`, `animate(target, {...})`, dan `createTimeline()` bila perlu rangkaian.
