# mediabunny — Mediabunny

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini. Dokumen ini ditulis dari README resmi repo (diambil sebagai teks biasa, 21 Nov 2026).

- **Repo:** https://github.com/Vanilagy/mediabunny
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Convert and export media in-browser"
- **Lisensi:** MPL-2.0
- **Peran di pipeline:** **konversi/export media di browser** — baca, tulis, dan konversi MP4/WebM/MP3/HLS tanpa server.

## Apa itu

Library JavaScript/TypeScript untuk membaca, menulis, dan mengonversi media langsung di browser (dan Node/Bun/Deno lewat `@mediabunny/server`). Ditulis dari nol, nol dependensi, sangat tree-shakeable (bisa sekecil 5 kB gzip). Bisa dibilang "FFmpeg untuk web": encode/decode 25+ codec video/audio/subtitle, akselerasi hardware via WebCodecs, presisi mikrodetik, streaming I/O untuk file besar.

## Kapan dipakai

- Butuh konversi/trim/resize/crop video di dalam aplikasi web atau dashboard (mis. alat web untuk pengguna) tanpa mengunggah file ke server.
- Butuh baca metadata/durasi/track video di browser sebelum diedit.
- Butuh export MP4/WebM dari canvas atau frame di browser.

## Cara pakai minimal

```bash
npm install mediabunny
```

Baca metadata:

```js
import { Input, ALL_FORMATS, BlobSource } from 'mediabunny';

const input = new Input({ source: new BlobSource(file), formats: ALL_FORMATS });
const duration = await input.computeDuration(); // detik
const videoTrack = await input.getPrimaryVideoTrack();
const audioTrack = await input.getPrimaryAudioTrack();
```

Buat MP4 baru dari canvas:

```js
import { Output, Mp4OutputFormat, BufferTarget, CanvasSource, Quality } from 'mediabunny';

const output = new Output({ format: new Mp4OutputFormat(), target: new BufferTarget() });
const videoSource = new CanvasSource(canvas, { codec: 'avc', bitrate: new Quality('high') });
output.addVideoTrack(videoSource);
await output.start();
// ... tambah frame ...
await output.finalize();
const buffer = output.target.buffer; // file MP4 jadi
```

Konversi (mis. ke WebM):

```js
import { Input, Output, Conversion, ALL_FORMATS, BlobSource, WebMOutputFormat } from 'mediabunny';

const input = new Input({ source: new BlobSource(file), formats: ALL_FORMATS });
const output = new Output({ format: new WebMOutputFormat(), target: new BufferTarget() });
const conversion = await Conversion.init({ input, output });
await conversion.execute();
```

## Catatan buat pengguna

- Mediabunny jalan di **browser**, bukan di VM — jadi tidak ada instalasi di sini; pakainya lewat npm di proyek web (mis. dashboard OpenDesign atau tool web lain).
- Format yang didukung: MP4, MOV, WebM, MKV, HLS, WAVE, MP3, Ogg, ADTS, FLAC, MPEG-TS.
- Lisensi MPL-2.0 (weak copyleft): bebas dipakai untuk proyek komersial termasuk closed-source; kalau kamu mengubah kode library-nya sendiri lalu mendistribusikannya, perubahan itu harus dipublikasikan di bawah MPL-2.0 juga.
- Untuk pipeline otomatis di VM ini, konversi tetap lebih praktis pakai ffmpeg langsung; Mediabunny bersinar kalau nanti ada alat edit berbasis web.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI (paket npm) — mediabunny 1.66.2, `npm install mediabunny` + `require('mediabunny')` OK di Node 20 (test-mediabunny/). Library browser (MPL-2.0, zero deps) untuk baca/tulis media — tidak ada repo clone (terblokir), tapi paket npm resminya teruji. Dipakai di browser/bundler, bukan CLI.
