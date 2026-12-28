---
name: tweakpane
description: Panel kecil untuk mengatur parameter dan memantau nilai secara real-time di web (terinspirasi dat.GUI). Pakai saat butuh kontrol live — slider angka, warna, boolean, point 2D/3D — untuk tuning animasi, shader, scene 3D, atau demo interaktif.
---

# Tweakpane — Parameter Realtime

- **Sumber:** https://github.com/cocopon/tweakpane
- **Dokumentasi:** https://tweakpane.github.io/docs/ (Getting Started, Input/Monitor Bindings, UI Components, Theming, Plugins)
- **Versi clone:** 4.0.5 — clone `--depth 1`, 23 Nov 2026
- **Lisensi:** MIT (Copyright (c) 2016 cocopon) — gratis, bebas dipakai komersial
- **Status verifikasi:** CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA — lihat catatan keamanan di bawah

## Deskripsi

Tweakpane adalah library panel ringkas untuk fine-tuning parameter dan memantau perubahan nilai secara real-time, terinspirasi dat.GUI. Tanpa dependensi (dependency-free), bisa diperluas lewat plugin, mendukung TypeScript, tema, dan impor/ekspor JSON. Binding: Number, String, Boolean, Color, Point 2D/3D/4D; komponen UI: Folder, Tab, Button, Separator; ada monitor binding read-only.

## Cara pakai singkat

```bash
npm install tweakpane
# Kalau pakai TypeScript: npm install @tweakpane/core
```

```javascript
import { Pane } from 'tweakpane';

const pane = new Pane();
const params = { speed: 1.0, color: '#ff8800', show: true };
pane.addBinding(params, 'speed', { min: 0, max: 5 });
pane.addBinding(params, 'color');
pane.addBinding(params, 'show');
```

Panduan migrasi dari dat.GUI: https://tweakpane.github.io/docs/migration/#datgui

## Isi folder (3,3 MB)

- `README.md`, `LICENSE.txt`, `package.json`
- `packages/` — source inti (`@tweakpane/core` dkk.)

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 3,3 MB, README + source lengkap tersimpan.
- **Belum terverifikasi install/import:** `npm install tweakpane` dan test import BELUM dijalankan. Saat batch ini berjalan, hasil clone memicu pemberitahuan cek risiko eksekusi sistem, sehingga instalasi/pengujian kode dari repo ini ditunda dan butuh persetujuan eksplisit pengguna sebelum dijalankan.
- **Yang masih butuh:** persetujuan pengguna untuk menjalankan `npm install` + test import singkat di folder test kecil. Tidak butuh API key.

## Satu kalimat

Tempel panel kontrol live ke halaman web dengan `npm install tweakpane` lalu `new Pane()` + `addBinding(obj, 'param')`.

## Verifikasi 23 Nov 2026

- **Paket npm: TERINSTAL & TERVERIFIKASI (import saja).** Proyek uji `test-js/`: `npm install tweakpane` → **tweakpane@4.0.5**. Test `node test.mjs`: `import * as tweakpane from 'tweakpane'` → `Pane: function`, exit 0. Catatan: `new Pane()` sendiri TIDAK diuji di Node karena butuh DOM/browser — verifikasi ini hanya membuktikan paket terinstal dan bisa di-import. Clone upstream sudah ada sebelumnya (3,3 MB, versi 4.0.5) — tidak di-clone ulang.
- Status lama "CLONE TERSIMPAN, VERIFIKASI INSTALL DITUNDA" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
