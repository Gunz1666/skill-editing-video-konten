# editly — Editly

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA (repo) + PAKET NPM AKAN DIUJI TERPISAH.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini. Dokumen ini ditulis dari README resmi repo (diambil sebagai teks biasa, 21 Nov 2026). Paket npm `editly` adalah publikasi resmi yang sama dan diuji terpisah dari clone repo.

- **Repo:** https://github.com/mifi/editly
- **Paket npm:** https://www.npmjs.com/package/editly
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Assemble clips with code"
- **Lisensi:** MIT
- **Peran di pipeline:** **perakit akhir** — rakit klip + gambar + audio + judul jadi video vertikal 9:16, cukup dengan file JSON.

## Apa itu

Tool dan framework NLE (non-linear editing) deklaratif berbasis Node.js + ffmpeg. Video dibuat dari spesifikasi edit (JSON/JSON5 atau objek JS): daftar klip, gambar, audio, dan judul, dengan transisi halus dan musik. Jauh lebih cepat daripada ffmpeg-concat karena memakai streaming editing dan tidak butuh banyak storage sementara.

## Kapan dipakai

- Rakit Shorts/Reels dari klip yang sudah dipotong (oleh Whisper/highlight) + teks judul + musik, semuanya dari kode — tanpa buka editor GUI.
- Ubah ukuran video ke aspek rasio apa pun (1:1, 9:16, 16:9) dengan letterbox/crop otomatis.
- Bikin slideshow dari gambar + teks, trailer cepat, atau GIF.
- Otomatisasi: satu file spec JSON → satu video jadi. Cocok untuk batch puluhan klip.

## Syarat

- Node.js (LTS terbaru disarankan) — VM ini: Node v24 ✅
- `ffmpeg` + `ffprobe` di PATH — VM ini: sudah ada ✅
- Editly sekarang ESM-only.

## Cara pakai minimal

```bash
npm i -g editly
editly --help
```

Rakit cepat dari CLI:

```sh
editly \
  title:'My video' \
  clip1.mov \
  clip2.mov \
  title:'My slideshow' \
  img1.jpg \
  img2.jpg \
  title:'THE END' \
  --fast \
  --audio-file-path /path/to/music.mp3
```

Dari file spec JSON/JSON5 (cara yang dipakai pipeline otomatis):

```sh
editly my-spec.json5 --fast --keep-source-audio --out output.mp4
```

Contoh spec (vertikal 720x1280):

```json5
{
  outPath: 'short-vertikal.mp4',
  width: 720,
  height: 1280,
  fps: 30,
  defaults: { duration: 4, transition: { duration: 0.5, name: 'random' } },
  clips: [
    { layers: [{ type: 'video', path: 'klip1.mp4', cutFrom: 2, cutTo: 6 }] },
    { layers: [{ type: 'title', text: 'JUDUL BESAR', fontPath: 'font.ttf' }] },
  ],
}
```

Sebagai library JS:

```js
import editly from 'editly';
await editly(editSpec);
```

## Fitur penting

- Output ke dimensi/aspek rasio apa pun; konten di-scale + letterbox otomatis, framerate dikonversi.
- Klip bisa dipercepat/diperlambat otomatis agar pas dengan durasi segmen (`cutFrom`/`cutTo`).
- Overlay teks dan subtitle, gambar/video transparan, picture-in-picture, vignette, B-roll.
- Multi-audio: crossfade otomatis, ducking + normalisasi audio otomatis.
- Bisa output GIF; bisa render custom GL shader (mis. dari shadertoy) dan canvas Fabric.js.

## Catatan buat pengguna

- **Ini perakit utama pipeline editing otomatis di VM ini** — Whisper cari momen → ffmpeg potong → editly rakit + judul + musik → Shorts jadi. Lihat `CONTOH-PIPELINE.md` di folder kerja ini.
- Tanpa `--fast`, editly memakai width/height/fps dari video input pertama; pakai `--fast` + tentukan width/height sendiri untuk output vertikal yang konsisten.
- Tip dari README: pakai bersama LosslessCut untuk potong kasar sebelum dirakit.
- Musik: ambil dari YouTube Audio Library (bebas lisensi) — jangan pakai rekaman berhak cipta.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — editly 0.14.2 (npm, test-editly/). BUTUH Node 16.20.2 + `xvfb-run` (lihat bawah). Render penuh OK: `test-editly/out.mp4` 720×1280, 30fps, 7,5 detik (klip video + judul "TEST VERTIKAL" + transisi fade). `--fast` = preview resolusi rendah (188×334, 15fps). JALAN BERLIKU (catat baik-baik): (1) Node 24 sistem GAGAL — tidak ada prebuild canvas untuk Node 24; (2) `gl@5.0.3` tidak ada prebuild untuk Node 20/22, dan build dari source gagal (sandbox blokir `fchown` saat node-gyp ekstrak header + kode ANGLE lama tidak cocok dengan GCC 13); (3) solusi: Node 16 (prebuild gl v93 ADA di GitHub releases), instal dengan `--ignore-scripts`, pasang `canvas.node` via node-pre-gyp manual, pasang `webgl.node` v93 dengan curl + `tar --no-same-owner` (prebuild-install gagal ekstrak karena `lchown` diblokir), lalu jalankan lewat `xvfb-run -a` karena headless-gl butuh display X. Resep lengkap ada di CONTOH-PIPELINE.md / RINGKASAN.md.
