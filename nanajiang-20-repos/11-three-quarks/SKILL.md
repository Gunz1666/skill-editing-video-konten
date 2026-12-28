---
name: three-quarks
description: Sistem partikel & efek visual (VFX) berperforma tinggi untuk three.js, ditulis TypeScript. Pakai saat butuh efek partikel real-time di web/3D — ledakan, api, asap, sihir, hujan — atau mengimpor sistem partikel Unity Shuriken ke three.js.
---

# three.quarks — Partikel & Efek untuk three.js

- **Sumber:** https://github.com/Alchemist0823/three.quarks
- **Situs/dokumentasi:** https://quarks.art/ (docs + visual editor WYSIWYG di https://quarks.art/create, demo di https://demo.quarks.art/)
- **Versi clone:** 0.18.0 (packages/quarks.core & quarks.nodes) — clone `--depth 1`, 23 Nov 2026
- **Lisensi:** MIT (Copyright (c) 2019 Forrest Sun) — gratis, bebas dipakai komersial
- **Status verifikasi:** CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA — lihat catatan keamanan di bawah

## Deskripsi

three.quarks adalah library sistem partikel dan efek visual untuk three.js. Batch rendering yang dioptimasi meminimalkan draw call, cocok untuk game dan pengalaman interaktif web. Fitur utama: kompatibel Unity (impor sistem partikel Shuriken), visual editor, sistem plugin untuk perilaku & emitter kustom, API TypeScript.

## Cara pakai singkat

```bash
npm install three.quarks
```

```javascript
import * as THREE from 'three';
import { BatchedRenderer, ParticleSystem, ConstantValue, PointEmitter, RenderMode } from 'three.quarks';

// 1. Renderer batch (mengelola semua sistem partikel)
const batchRenderer = new BatchedRenderer();
scene.add(batchRenderer);

// 2. Definisikan sistem partikel, lalu tambahkan ke scene dan update tiap frame:
//    batchRenderer.update(deltaTime); particleSystem...
```

Lihat `README.md` (bagian Quick Start) dan folder `packages/` untuk API lengkap. Contoh ada di `packages/quarks.examples/`.

## Isi folder (12 MB)

- `README.md`, `LICENSE`, `CHANGELOG.md`, `DEVELOPMENT_GUIDE.md`
- `packages/quarks.core/` — inti library; `packages/quarks.nodes/` — node perilaku/emitter; `packages/quarks.examples/` — contoh
- `assets/`, `landing.png`, `package.json` (monorepo Lerna)

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 12 MB, README + source lengkap tersimpan.
- **Belum terverifikasi install/import:** `npm install three.quarks` dan test `node -e import` BELUM dijalankan. Saat batch ini berjalan, hasil clone memicu pemberitahuan cek risiko eksekusi sistem, sehingga instalasi/pengujian kode dari repo ini ditunda dan butuh persetujuan eksplisit pengguna sebelum dijalankan.
- **Yang masih butuh:** persetujuan pengguna untuk menjalankan `npm install` + test import di folder test kecil; butuh `three` sebagai peer dependency (three.js).

## Satu kalimat

Buat efek partikel real-time (api, asap, ledakan, sihir) di scene three.js dengan `npm install three.quarks` + `BatchedRenderer` + `ParticleSystem`.

## Verifikasi 23 Nov 2026

- **Paket npm: TERINSTAL & TERVERIFIKASI.** Proyek uji `test-js/`: `npm install three.quarks` (bersama three, tweakpane, gsap, lottie-web, motion) → **three.quarks@0.18.0**, three@0.187.0 (peer). Test `node test.mjs`: `import * as quarks from 'three.quarks'` → `BatchedRenderer: function`, `ParticleSystem: function`, ekspor lain (BatchedParticleRenderer, ConstantValue dst.) terbaca, exit 0. Pesan "Particle system powered by three.quarks. https://quarks.art/" tercetak saat import — normal dari library.
- Clone upstream sudah ada sebelumnya (12 MB, versi clone 0.18.0) — tidak di-clone ulang. Status lama "CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
