---
name: gsap
description: GSAP (GreenSock Animation Platform) — library animasi JavaScript framework-agnostic: timeline, easing, ScrollTrigger, MorphSVG, SplitText, MotionPath, FLIP, Draggable. Pakai saat butuh animasi web yang halus dan terkontrol — CSS, SVG, canvas, React/Vue, scroll — dengan sequencing presisi.
---

# GSAP — Timeline Animasi (Sekarang 100% Gratis)

- **Sumber:** https://github.com/greensock/GSAP
- **Dokumentasi:** https://gsap.com/docs (panduan instalasi: https://gsap.com/install)
- **Versi clone:** 3.15.1 — clone `--depth 1`, 23 Nov 2026
- **Lisensi:** Lisensi standar GSAP "no charge" (https://gsap.com/standard-license) — **100% GRATIS termasuk semua plugin bonus** (SplitText, MorphSVG, dll. yang dulu berbayar Club GSAP) berkat Webflow; gratis bahkan untuk komersial. Bukan MIT — baca lisensi standar di situsnya.
- **Status verifikasi:** CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA — lihat catatan keamanan di bawah

## Deskripsi

GSAP adalah library animasi JavaScript tanpa dependensi yang dipakai di 12+ juta situs. Inti: manipulator properti berkecepatan tinggi dengan sequencing timeline, kontrol presisi, dan easing lengkap. Animasikan CSS, SVG, canvas, React, Vue, WebGL, warna, string, motion path — apa pun yang bisa disentuh JavaScript. Plugin utama: ScrollTrigger (animasi berbasis scroll), SplitText, MorphSVG, MotionPathPlugin, Flip, Draggable, Observer, `gsap.matchMedia()` untuk animasi responsif. Semua jaringan iklan besar mengecualikan GSAP dari perhitungan ukuran file.

## Cara pakai singkat

```bash
npm install gsap
# atau CDN:
# <script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
```

```javascript
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);

gsap.to(".box", { x: 100, rotation: 360, duration: 1, ease: "power2.out" });

// Timeline:
const tl = gsap.timeline();
tl.to(".a", { opacity: 1, y: 0 }).to(".b", { scale: 1.2 }, "-=0.3");
```

## Isi folder (8,1 MB)

- `README.md`, `SECURITY.md`, `package.json`
- `src/` — source; `dist/` — build siap pakai; `esm/` — modul ES; `types/` — definisi TypeScript

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 8,1 MB, README + source + build `dist/` lengkap tersimpan.
- **Belum terverifikasi install/import:** `npm install gsap` dan test import BELUM dijalankan. Saat batch ini berjalan, hasil clone memicu pemberitahuan cek risiko eksekusi sistem, sehingga instalasi/pengujian kode dari repo ini ditunda dan butuh persetujuan eksplisit pengguna sebelum dijalankan.
- **Yang masih butuh:** persetujuan pengguna untuk menjalankan `npm install` + test import singkat di folder test kecil. Tidak butuh API key; tidak ada biaya (gratis).

## Satu kalimat

Animasikan apa pun di web dengan `npm install gsap`, `gsap.to()` / `gsap.timeline()`, dan plugin seperti ScrollTrigger bila perlu animasi scroll.

## Verifikasi 23 Nov 2026

- **Paket npm: TERINSTAL & TERVERIFIKASI.** Proyek uji `test-js/`: `npm install gsap` → **gsap@3.15.1**. Test `node test.mjs`: `import gsap from 'gsap'` → `gsap version: 3.15.1`, tween objek polos `gsap.to(obj, {x: 100, duration: 0})` → `obj.x = 100`, exit 0. Clone upstream sudah ada sebelumnya (8,1 MB, versi 3.15.1) — tidak di-clone ulang.
- Status lama "CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
