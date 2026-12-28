# mg-styles-15

## Apa itu

15 gaya motion design (MG), masing-masing satu film 10 detik, dibuat oleh Claude Opus 5.5
dengan menulis kode — bukan image/video generation. Gambarnya kode (SVG, Canvas, WebGL,
Three.js; film 3D memakai Blender), dan soundtrack-nya disintesis dari kode (`audio.py`
per film, memakai toolkit `lib/audio` + 103 sampel instrumen). Setiap gaya disertai
catatan gaya, prompt lengkap, dan source lengkap.

15 gaya: Frame-by-Frame / Line Boil, Isometric 2.5D, Flat Vector, Line Art, 3D Render,
Shape Morph, Sticker Explainer, Cyberpunk HUD / FUI, Collage / Cut-out, Aurora &
Glassmorphism, Geometric Bauhaus, 80s Synthwave / VHS, Pixel Art, Liquid Motion,
Variety Captions (9:16 vertikal).

- **Sumber:** https://github.com/Vincentwei1021/mg-styles-15
- **Lisensi:** MIT
- **Bintang:** ~4.750
- **Halaman demo:** https://vincentwei1021.github.io/mg-styles-15/

## Status instalasi (10 Des 2026, VM karakter)

**TERINSTAL + TERVERIFIKASI — render uji berhasil.**

- Clone: BERHASIL. `git clone --depth 1` exit code 0, 389 file, 1,2 GB
  (termasuk `videos/` ~420 MB — normal). Commit HEAD:
  `16afcb761f071b735852cdbb7de1231239123766`.
- `npm install`: BERHASIL — 68 paket, exit 0. Versi terpasang sesuai pin
  `package.json`: puppeteer-core 25.12.0, three 0.186.1, d3 7.9.0,
  opentype.js 2.0.0, simplex-noise 4.0.3, topojson-client 3.1.0.
- `pip install -r requirements.txt` (venv `.venv`, Python 3.12.3): BERHASIL,
  exit 0 — semua paket pin terpasang (numpy 2.4.6, scipy 1.16.3, librosa
  0.11.0, rembg 2.0.78, opencv-python 5.0.0.93, dsb.).
- Tambahan di luar `requirements.txt`: `pip install "rembg[cpu]"` — ternyata
  `requirements.txt` tidak menyertakan `onnxruntime`, padahal rembg butuh
  backend itu untuk jalan (`import rembg` semula memberi peringatan "No
  onnxruntime backend found"). Setelah ditambah (onnxruntime 1.32.0 +
  flatbuffers + protobuf, semua PyPI standar), `import rembg` bersih,
  rembg 2.0.78 OK.
- Chromium: memakai cache Playwright yang sudah ada
  (`~/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome`), TIDAK
  mengunduh ulang.
- Render uji: BERHASIL — lihat bagian "Verifikasi" di bawah.
- Persetujuan pengguna: 10 Des 2026 22:54 WIB ("Ya udah install kan kita
  butuh") — kata "lanjut" yang diminta execution-risk check runtime.

### Dua masalah saat instalasi (keduanya teratasi, bukan red flag)

1. **Argumen GPU default render.mjs tidak cocok untuk VM tanpa GPU.**
   `harness/render.mjs` di Linux memakai `--use-gl=angle --use-angle=gl-egl
   --enable-gpu`; di VM ini halaman tidak pernah `__ready` (timeout 300 dtk,
   "frame got detached"). Solusi: override lewat env
   `MG_GPU_ARGS="--use-gl=angle --use-angle=swiftshader --no-sandbox
   --disable-gpu-watchdog --disable-gpu-process-crash-limit"` (render
   software SwiftShader). Sudah dites: halaman `__ready` dalam 1,1 detik.
2. **Font film tidak ada di repo → `document.fonts.load()` melempar
   NetworkError dan modul demo berhenti sebelum `window.__ready = true`.**
   Ini perilaku yang sudah diketahui (font memang tidak termasuk di repo),
   tapi dampaknya lebih dari sekadar "tampilan huruf beda": tanpa file font,
   render tidak jalan sama sekali. Solusi sementara untuk uji: pasang font
   pengganti dari sistem di lokasi yang diminta README repo (lokasi ini
   di-`gitignore`, jadi bukan modifikasi repo):
   - `assets/fonts/latin/fredoka/Fredoka-VF.ttf` ← salinan DejaVu Sans Bold
     sistem (`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`)
   - `assets/fonts/cjk/resourcehanrounded/ResourceHanRoundedCN-Bold.ttf` ←
     face "Noto Sans CJK SC Bold" yang diekstrak dari
     `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc` memakai fonttools
     (sudah ada di venv)
   Huruf di hasil render jadi BUKAN Fredoka / Resource Han Rounded asli —
   tampilannya berbeda dari film referensi, tapi pipeline render terbukti
   jalan. Untuk hasil yang sama persis dengan aslinya, pengguna perlu
   menyediakan file font asli (Fredoka OFL dari Google Fonts, Resource Han
   Rounded) dan meletakkannya di path yang sama.

## Cara install (SUDAH dijalankan & berhasil, 10 Des 2026)

Dari root repo (`~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-10/mg-styles-15/`):

```bash
npm install
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install "rembg[cpu]"   # tambahan: onnxruntime tidak ada di requirements.txt
```

Perintah render WAJIB pakai dua env var ini (lihat "Dua masalah" di atas):

```bash
export MG_CHROME=$HOME/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome
export MG_GPU_ARGS="--use-gl=angle --use-angle=swiftshader --no-sandbox --disable-gpu-watchdog --disable-gpu-process-crash-limit"
```

Kebutuhan (sesuai README repo):

| Kebutuhan | Untuk | Keterangan |
|---|---|---|
| Node.js 22.12+ | Renderer + paket npm film | VM sudah Node v24.22.1 |
| Google Chrome | Tangkap frame headless (puppeteer-core, tidak ikut unduh Chrome) | Pakai cache Playwright yang sudah ada: `MG_CHROME=$HOME/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome`; jangan unduh ulang |
| ffmpeg | Gabung gambar + suara | Sudah ada (ffmpeg 8.1.2) |
| Python 3.11+ | Soundtrack (`audio.py`) + script aset | VM Python 3.12.3, pakai venv di dalam repo |
| Blender | Hanya film 3D | Lihat `demos/04-3d-render/README.md` |
| Font | Huruf sesuai film | TIDAK termasuk di repo; daftar di `assets/fonts/README.md` — saat ini terpasang font PENGGANTI sistem (DejaVu Sans Bold + Noto Sans CJK SC Bold) supaya render jalan; untuk tampilan asli sediakan font asli di path yang sama |

## Cara pakai (sesuai README repo, sudah dites di VM)

```bash
# dari root repo, dengan MG_CHROME + MG_GPU_ARGS ter-set (lihat atas)
.venv/bin/python demos/01-flat-vector/audio.py   # soundtrack → demos/01-flat-vector/out/audio.wav
node harness/render.mjs demos/01-flat-vector --scale 0.5 --from 0 --to 3 --out demos/01-flat-vector/out/test-3s.mp4
python3 -m http.server 8000                    # preview: http://localhost:8000/harness/preview.html?demo=01-flat-vector
```

Render penuh 10 detik: hilangkan `--from/--to` dan `--scale 0.5`
(1920×1080 penuh, ~0,3 dtk/frame di CPU VM ini → ~90 detik untuk 3 detik,
~10 menit untuk 10 detik penuh; `--workers` bisa menaikkan paralelisme
tapi RAM VM ~7 GB jadi jangan berlebihan).

- Serve dari root repo: path di dalam film (`/assets/...`, `/node_modules/...`)
  relatif terhadap root.
- Cara kerja render: tiap film adalah halaman web dengan `window.renderAt(t)`;
  renderer menangkap tiap frame di headless Chrome, lalu ffmpeg menggabungkan
  frame + soundtrack jadi MP4 10 detik.
- Bikin film dari prompt: buka satu file di `prompts/`, kirim seluruh blok prompt
  ke AI yang bisa menulis kode + menjalankan perintah. Yang boleh diganti hanya
  `Creative seed` (cerita, brand, copy, warna) dan `Output` (mis. vertikal
  1080×1920); `Signature features` dipertahankan karena itu ciri gaya.
- Gaya baru: isi empat bagian di `template.md`.
- Review: `rubric.md` dipakai untuk dua ronde review/revisi oleh AI kedua.

## Isi repo

| Path | Isi |
|---|---|
| `index.html`, `site/` | Halaman showcase (film, deskripsi, prompt, browser source, EN + ZH) |
| `videos/` | 15 film + cover frame (8 stream asli, 7 re-encode H.264 < 28 Mb/s) |
| `prompts/` | Satu prompt lengkap per gaya |
| `demos/<nama>/` | Source tiap film: `index.html` + JS, `audio.py`, `cues.json`, script aset |
| `harness/render.mjs` | Renderer: tangkap frame di headless Chrome, mux dengan ffmpeg |
| `harness/preview.html` | Preview/scrub film di browser |
| `lib/audio/` | Toolkit mgaudio + 103 sampel instrumen |
| `assets/` | Tekstur + HDRI bersama; daftar font (file font tidak termasuk) |

## Batasan VM

- Tanpa GPU, tanpa display — render CPU via headless Chrome + SwiftShader
  (software GL). WAJIB set `MG_GPU_ARGS` seperti di atas; argumen GPU
  default repo (`gl-egl` + `--enable-gpu`) membuat render gagal di VM ini.
- Chrome TIDAK ikut terunduh bersama puppeteer-core; di VM ini dipakai cache
  Playwright `~/.cache/ms-playwright/chromium-1255/` (jangan unduh ulang).
- `rembg` akan mengunduh model ONNX u2net ~170 MB saat pertama dipakai — itu
  perilaku normal rembg, bukan jebakan. (Belum dites di sesi ini.)
- File font tidak termasuk di repo — DAN tanpa file font, demo gagal total
  (`document.fonts.load()` throw), bukan cuma hurufnya beda. Saat ini
  terpasang font pengganti sistem (DejaVu Sans Bold + Noto Sans CJK SC
  Bold); untuk tampilan asli, sediakan font asli di path yang sama.
- Render 10 detik penuh 1920×1080 ≈ 300 frame × ~0,3 dtk ≈ 1,5–2 menit
  capture + mux ffmpeg (lebih lama kalau `--mb` motion blur > 1).
- Blender HANYA dibutuhkan film 3D (`demos/04-3d-render`) — belum
  diinstal/dites.

## Verifikasi

**TERVERIFIKASI 10 Des 2026 16:11 WIB — render uji berhasil.**

- Audio: `.venv/bin/python demos/01-flat-vector/audio.py`, exit 0 (±60 dtk)
  → `demos/01-flat-vector/out/audio.wav` 2.880.044 byte + `audio_spec.png`
  786.573 byte.
- Render: `node harness/render.mjs demos/01-flat-vector --scale 0.5 --from 0
  --to 3 --out demos/01-flat-vector/out/test-3s.mp4` (dengan `MG_CHROME` +
  `MG_GPU_ARGS` SwiftShader), exit 0, 90/90 frame dalam 33,5 detik
  (~0,3 dtk/frame).
- File hasil: `demos/01-flat-vector/out/test-3s.mp4` — **672.940 byte**,
  sha256 `a4ffe6e10d00c4a8…` (16 hex pertama).
- `ffprobe`: video **h264, 960×540, 30 fps, 90 frame, durasi 3,000 dtk**;
  audio **aac, durasi 2,986 dtk**; durasi total file 3,000 dtk.
- Isi frame dicek visual (frame detik ke-2): adegan kota flat-vector
  tampil benar — gedung warna-warni, matahari, awan, bus merah — bukan
  layar kosong/hitam.
- Belum dites: render 10 detik penuh 1920×1080, 14 gaya lain, film 3D
  (butuh Blender), dan pemakaian rembg (model u2net belum diunduh).
