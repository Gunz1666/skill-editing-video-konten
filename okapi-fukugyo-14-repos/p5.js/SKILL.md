---
name: p5.js
description: p5.js — library creative coding gratis untuk menggambar generatif, interaktif, dan audio-visual di web dengan setup()/draw(). Pakai saat butuh seni generatif, visualisasi, atau sketch interaktif dalam beberapa baris kode.
---

# p5.js — Creative Coding untuk Web

- **Sumber:** https://github.com/processing/p5.js
- **Dokumentasi:** https://p5js.org/reference — tutorial: https://p5js.org/tutorials — contoh: https://p5js.org/examples — editor web: https://editor.p5js.org
- **Versi clone:** 2.4.0 — clone `--depth 1`, 24 Nov 2026
- **Lisensi:** LGPL-2.1 (bukan MIT — perhatikan bila dipakai di proyek tertutup; pemakaian sebagai library di web umumnya boleh, baca lisensinya)
- **Status verifikasi:** TERVERIFIKASI 24 Nov 2026 — p5 2.4.0 (npm), sketch Node OK + frame PNG 400×400 tersimpan (lihat bukti di bawah)

## Deskripsi

p5.js adalah library JavaScript gratis dan open-source untuk creative coding — "membuat sketsa dengan kode". Satu halaman web diperlakukan sebagai kanvas: gambar bentuk, warna, gambar, teks, suara, dan interaksi mouse/sentuh dengan fungsi sederhana. Cocok untuk seni generatif, visualisasi data yang hidup, instalasi interaktif, dan belajar coding lewat visual.

Pola intinya dua fungsi:
- `setup()` — jalan sekali di awal (mis. `createCanvas(400, 400)`)
- `draw()` — jalan berulang tiap frame (default 60 fps); semua gambar digambar ulang di sini

Fitur utama: gambar 2D (bentuk, kurva, bezier), warna (RGB/HSB, colorjs.io), gambar & piksel, teks & font, input (mouse, keyboard, sentuh), suara (p5.sound sebagai add-on), DOM, data (JSON/CSV/tabel), WebGL 3D, dan WebGPU (baru di 2.x). Banyak library komunitas (add-on) tersedia di https://p5js.org/libraries.

## Cara pakai singkat

```bash
npm install p5
# atau pakai build siap pakai dari clone ini: lib/p5.min.js
# atau CDN: https://cdn.jsdelivr.net/npm/p5@2/lib/p5.min.js
```

```html
<script src="https://cdn.jsdelivr.net/npm/p5@2/lib/p5.min.js"></script>
<script>
function setup() {
  createCanvas(400, 400);
  background(255);
}

function draw() {
  circle(mouseX, mouseY, 80);
}
</script>
```

```javascript
// Contoh generatif: partikel acak
let particles = [];
function setup() {
  createCanvas(400, 400);
  for (let i = 0; i < 100; i++)
    particles.push({ x: random(width), y: random(height), s: random(2, 8) });
}
function draw() {
  background(20);
  fill(255, 200, 0);
  noStroke();
  for (const p of particles) {
    circle(p.x, p.y, p.s);
    p.y += 1; if (p.y > height) p.y = 0;
  }
}
```

## Isi folder (41 MB)

- `README.md`, `package.json`, `license.txt`
- `src/` — source; `lib/` — build siap pakai (`p5.min.js`, `p5.js`, `p5.esm.js`, varian WebGPU); `types/` — definisi TypeScript
- `docs/`, `contributor_docs/`, `preview/`

## Kapan dipakai

- Seni generatif / pola / partikel untuk konten visual (thumbnail, latar video, karya).
- Visualisasi data yang bergerak untuk Mra News (grafik hidup, peta interaktif sederhana).
- Prototipe interaktif cepat — ide visual bisa dicoba dalam hitungan menit di editor web p5.js.
- Belajar dan mengajar coding lewat hasil visual langsung.

## Batasan

- **Lini utama sekarang 2.x** (clone ini 2.4.0); p5.js 1.x hanya di branch `v1` dan tidak lagi dikembangkan aktif — contoh/tutorial lama 1.x bisa butuh penyesuaian kecil.
- Render di browser (canvas 2D/WebGL/WebGPU); di Node butuh subpath `p5/node` dan tanpa tampilan.
- Performa tergantung jumlah objek yang digambar per frame — ribuan partikel sederhana masih lancar; puluhan ribu butuh optimasi (gambar statis ke `createGraphics` atau pakai shader).
- Repo upstream berisi pedoman kontributor (`AGENTS.md`, `CONTRIBUTING.md`, `AI_USAGE_POLICY.md`) untuk orang yang mau berkontribusi ke library p5.js — skill ini untuk MEMAKAI p5.js di proyek sendiri, bukan untuk berkontribusi ke repo upstream.

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 41 MB, README + source + build `lib/` lengkap tersimpan, folder `.git` sudah dihapus.
- **TERVERIFIKASI 24 Nov 2026** (setelah persetujuan eksplisit pengguna 24 Nov 14:41 WIB atas cek risiko eksekusi): `npm install p5` di folder test terpisah (`p5-test/`) → **p5 2.4.0**. Test `p5-test/test.mjs` (subpath `p5/node`, sketch instance mode: canvas 400×400, lingkaran merah di tengah): piksel tengah `[255,0,0,255]`, piksel sudut `[255,255,255,255]`, frame tersimpan sebagai `p5-test/frame.png` (4.482 byte, PNG 400×400 RGBA, terverifikasi `file`); output akhir "P5 OK". Tidak butuh API key; gratis, LGPL-2.1.
- **Resep Node headless (penting, 4 jebakan dipecahkan):** p5 2.4.0 di Node butuh shim DOM sebelum `import('p5/node')`: (1) `jsdom` 31.0.1 (`pretendToBeVisual: true`) untuk `window`/`document`; (2) `@napi-rs/canvas` 1.2.0 — jsdom 31 TIDAK lagi memakai paket `canvas` lama (yang terinstal 3.2.3 tidak dipakai jsdom 31); (3) samakan kelas `AbortController`/`AbortSignal`/`Event*` + `requestAnimationFrame`/`cancelAnimationFrame` dengan milik jsdom (`globalThis.navigator` hanya-getter di Node 24, pakai `Object.defineProperty`); (4) `Path2D`/`ImageData`/`DOMPoint`/`DOMMatrix`/`DOMRect`/`Image` dari `@napi-rs/canvas` sebagai global. Tanpa shim ini: `document is not defined` → `AbortSignal` ditolak → `getContext()` null → `cancelAnimationFrame is not defined` → `Path2D is not defined`. Resep lengkap ada di `p5-test/test.mjs`.

## Satu kalimat

Seni generatif di web dalam hitungan baris dengan `npm install p5`, `setup()` + `draw()`, dan `createCanvas()`.
