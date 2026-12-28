# Tone.js — Skill

> Synth, beat, dan efek suara di browser — framework Web Audio API.
> Repo: https://github.com/Tonejs/Tone.js

## Fakta

- **Versi terinstal:** 15.5.73 (clone `--depth 1`, 24 Nov 2026)
- **Lisensi:** MIT (bebas komersial)
- **Bahasa:** TypeScript → build ke `build/esm/` (ESM) + `build/Tone.js` (UMD)
- **Dependensi runtime utama:** `standardized-audio-context` 25.3.77
- **Lokasi di VM:** `~/workspace/custom-skills/okapi-fukugyo-14-repos/tonejs/`
- **Status:** ✅ TERVERIFIKASI — build sukses + render offline ke WAV di Node
  terbukti jalan (lihat `test-node/contoh-tonejs.wav`, 2 detik, 44,1 kHz,
  stereo, peak 0,54, tanpa clipping)

## Cara instal (sudah dilakukan di VM ini)

```bash
cd ~/workspace/custom-skills/okapi-fukugyo-14-repos
git clone --depth 1 https://github.com/Tonejs/Tone.js.git tonejs
cd tonejs
npm install            # 1059 paket, ~3 menit
npm run build          # tsc + webpack → build/esm/index.js & build/Tone.js
```

Folder `.git` sudah dihapus untuk hemat disk. `node_modules/` (±390 MB)
dipertahankan agar build bisa diulang tanpa unduh ulang.

## Pemakaian normal (browser)

Tone.js adalah library browser — semua contoh di `examples/` berupa halaman
HTML. Pola dasar:

```js
import * as Tone from "tone";

// Synth sederhana → speaker
const synth = new Tone.PolySynth(Tone.Synth).toDestination();
synth.triggerAttackRelease("C4", "8n");

// Efek: delay
const delay = new Tone.FeedbackDelay("8n", 0.4);
synth.connect(delay);
delay.toDestination();

// Jadwal via Transport
Tone.getTransport().schedule((time) => {
  synth.triggerAttackRelease("E4", "8n", time);
}, 0);
```

Lihat `examples/` untuk puluhan contoh (synth, sampler, efek, meter, DAW).

## Render offline di Node (TERVERIFIKASI di VM ini)

Tone.js bisa dipakai di Node untuk **render offline ke file** (bukan
playback real-time) dengan `Tone.Offline`. Butuh polyfill Web Audio API
native: `node-web-audio-api`.

Contoh lengkap: `test-node/render-offline.mjs` (jalankan `node render-offline.mjs`
dari folder `test-node/`). Intinya:

```js
import * as NodeWebAudio from "node-web-audio-api";

// 1. Polyfill — WAJIB sebelum import Tone, dan import Tone HARUS dinamis
//    (ESM menaikkan `import` statis, sehingga standardized-audio-context
//    sempat membaca konstruktor native SEBELUM assignment global berjalan).
globalThis.window = globalThis;
for (const [key, value] of Object.entries(NodeWebAudio)) {
  if (key !== "default" && key !== "mediaDevices" && typeof value === "function") {
    globalThis[key] = value;
  }
}
const Tone = await import("../build/esm/index.js");

// 2. Render offline 2 detik (durasi, channel, sampleRate eksplisit)
const buffer = await Tone.Offline(({ transport }) => {
  const synth = new Tone.PolySynth(Tone.Synth, {
    oscillator: { type: "triangle" },
    envelope: { attack: 0.01, decay: 0.2, sustain: 0.3, release: 0.5 },
    volume: -14,
  });
  const delay = new Tone.FeedbackDelay("8n", 0.35);
  synth.connect(delay);
  delay.toDestination();
  transport.schedule((t) => synth.triggerAttackRelease(["C4", "E4", "G4"], "8n", t), 0);
  transport.schedule((t) => synth.triggerAttackRelease(["A4", "C5", "E5"], "8n", t), 0.5);
  transport.schedule((t) => synth.triggerAttackRelease(["F4", "A4", "C5"], "8n", t), 1.0);
  transport.schedule((t) => synth.triggerAttackRelease(["G4", "B4", "D5"], "4n", t), 1.5);
  transport.start(0);
}, 2, 2, 44100);

// 3. buffer = ToneAudioBuffer → getChannelData(c) → tulis WAV 16-bit PCM
//    (fungsi writeWav ada di render-offline.mjs)
```

Hasil verifikasi (24 Nov 2026):
`rendered: 2 ch, 2.000 s, 44100 Hz` — `peak amplitude: 0.5390` —
`contoh-tonejs.wav` lolos `ffprobe` (pcm_s16le, 44100 Hz, stereo, 2,000 dtk).

## Jebakan yang sudah ditemukan (jangan ulangi)

1. **Library sistem `libpipewire-0.3.so.0` wajib ada.** Modul native
   `node-web-audio-api` gagal dimuat tanpanya
   (`ERR_DLOPEN_FAILED: libpipewire-0.3.so.0`). Perbaikan:
   `sudo apt-get install -y libpipewire-0.3-0`.
2. **`window` harus ada.** `standardized-audio-context` membaca konstruktor
   native dari `window` (`createWindow()` → `null` kalau `window`
   undefined) → error `Missing the native OfflineAudioContext constructor`.
   Perbaikan: `globalThis.window = globalThis`.
3. **Semua konstruktor Web Audio harus jadi global.** `isNativeAudioParam`
   memeriksa `anything instanceof window.AudioParam` — kalau `AudioParam`
   tidak di-global-kan, Tone gagal di `Listener` (`param must be an
   AudioParam`). Perbaikan: salin SEMUA export fungsi `node-web-audio-api`
   ke `globalThis` (lihat contoh di atas).
4. **SampleRate harus eksplisit.** `Tone.Offline(cb, dur)` memakai default
   `getContext().sampleRate`, dan di VM tanpa audio device nilainya 0 →
   panjang buffer 0 → `Invalid length: 0`. Perbaikan: panggil
   `Tone.Offline(cb, durasi, channel, 44100)`.
5. **Versi `node-web-audio-api` penting** (diuji 24 Nov 2026):
   - `2.3.0` — GAGAL: error borrow Rust (`cannot be borrowed mutably…`)
     saat standardized-audio-context mengakses `.listener`.
   - `0.5.0` — GAGAL: `OfflineAudioContext.addEventListener is not a
     function`, dan biner lamanya menggantung di Node 24.
   - **`1.0.9` — BERHASIL** (dipakai di `test-node/`). Jangan naikkan ke
     2.x tanpa menguji ulang.
6. **Volume synth dijaga** (`volume: -14` pada contoh): tanpa itu peak
   mencapai 2,70 dan WAV ter-clipping (writer memotong ke ±1).

## Batasan

- **Tidak ada audio device di VM** (headless, tanpa sound card):
  `new AudioContext()` gagal (`cpal backend error … DeviceUnavailable`),
  sehingga **playback real-time / `Tone.start()` TIDAK BISA** di VM ini.
  Yang bisa: **render offline** (`Tone.Offline`) ke file WAV — sudah
  terbukti. Untuk mendengar hasilnya, putar file WAV di perangkat lain.
- Render offline memakai CPU saja dan cepat (2 detik audio < 15 detik).
- Tone.js sendiri murni sintesis/effek — bukan generator musik AI (itu
  MusicGen di folder `audiocraft/`).

## Kapan dipakai

- Bikin BGM/sound effect sintetis untuk video (mis. backsound promo Mra
  News) tanpa file audio eksternal — nada, chord, dan efek bisa ditulis
  sebagai kode dan di-render ke WAV.
- Prototyping aransemen/beat sebelum masuk DAW.
- Dipasangkan dengan MusicGen: MusicGen menghasilkan melodi/BGM, Tone.js
  menambahkan lapisan synth/efek atau membuat jingle pendek.

## File penting

- `build/esm/index.js` — entry ESM hasil build (dipakai contoh Node)
- `build/Tone.js` — bundle UMD untuk browser
- `test-node/render-offline.mjs` — contoh render offline → WAV
- `test-node/contoh-tonejs.wav` — hasil render contoh (2 detik)
- `test-node/package.json` — dep uji Node (`node-web-audio-api@1.0.9`)
- `examples/` — puluhan contoh browser (HTML)
