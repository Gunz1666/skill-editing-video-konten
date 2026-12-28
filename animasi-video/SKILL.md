# Animasi Video — Master Index Skill

Disusun 10 Des 2026 untuk pengguna. Menyatukan SEMUA skill animasi/video di
VM karakter (6 repo baru dari postingan X @okapi_fukugyo 10 Des 2026 + 11 repo
yang sudah ada + skill terkait lain), dipetakan ke kebutuhan nyata.

Sumber batch baru: https://x.com/okapi_fukugyo/status/2130861843627565531
(alur postingan: meniru → gaya → gerakkan → suara → export; peringatan
penutup: frame pertama video jadi thumbnail — kalau kelihatan "AI banget"
orang tidak akan memutar videonya).

## Status batch baru (10 Des 2026) — BACA DULU

Folder batch: `~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-10/`

| Repo | Status 10 Des 2026 | Bukti |
|---|---|---|
| huashu-art-motion | ✅ TERINSTAL & TERVERIFIKASI | Render nyata: `verification/vangogh-3s.mp4` — 3,8 MB, 3 detik, 960×540, 24 fps, h264, exit 0 (ffprobe terverifikasi ulang) |
| mg-styles-15 | ✅ TERINSTAL & TERVERIFIKASI (10 Des 2026 ~23:11 WIB) | Render nyata: `demos/01-flat-vector/out/test-3s.mp4` — 672.940 byte, H.264 960×540 30 fps, 90 frame, 3,000 dtk, audio AAC; frame detik ke-2 dicek visual (kota flat-vector, gedung warna-warni, bus merah). Catatan: font ASLI tidak ada di repo — render uji pakai font pengganti sistem (DejaVu/Noto CJK); butuh `MG_GPU_ARGS` SwiftShader + `MG_CHROME` (lihat SKILL.md repo) |
| cinetic | ✅ TERINSTAL & TERVERIFIKASI (10 Des 2026 ~23:03 WIB) | Render nyata: `probe-film/out/main-preview.mp4` — 38.459 byte, H.264 960×540 30 fps, 90 frame, 3,000 dtk (mode CPU `CINETIC_GL=swangle`) + `main-sheet.png` 104.382 byte. Catatan: /tmp VM hanya 512 MB — render WAJIB arahkan TMPDIR ke disk (`TMPDIR=$PWD/.tmp`) |
| anidoodle | ✅ TERINSTAL & TERVERIFIKASI (10 Des 2026 ~22:59 WIB) | Render nyata: `verification/balloon-draw-2s.mp4` — 12.745 byte, h264 270×270 30 fps, 60 frame, 2,000 dtk + GIF 23.874 byte + frame PNG 814.781 byte (gaya Crayon, deterministik — md5 sama di 2× gambar). Sound pack 373 MB TIDAK diunduh. Catatan: proyek contoh scaffold (`~/workspace/anidoodle-test/`) sempat ditandai execution-risk check — tidak dipakai; verifikasi lewat engine di repo |
| reanimate | ✅ TERINSTAL & TERVERIFIKASI (10 Des 2026 ~23:08 WIB) | Terinstal global via `npx skills add` (`~/.claude/skills/reanimate`); test capture → rebuild → compare: jam virtual 51/51 frame, mean mismatch 0,00% (batas 2%), timing error 0 dtk. Bukti: `verifikasi-test-2026-12-10/ref-jam-virtual-video.mp4` (H.264 800×600, 2,04 dtk). Pakai `--clock virtual` untuk hasil eksak (jam realtime timing FAIL tipis karena jitter). Catatan: `bunx` tidak ada di VM — pakai `bun x`; Chromium rev 1248 terunduh |
| motionmaxxing | ✅ TERINSTAL & TERVERIFIKASI (10 Des 2026 ~22:55 WIB) | install.sh exit 0 (isi SAMA dengan yang dibaca saat riset); gates G0–G5 dites pada film demo "Kestrel" 9 detik (270 frame, 960×540): G0/G1/G2/G4/G5 PASS, G3 FAIL jujur (end hold 1,43 dtk > 1,40 dtk — cacat film demo sendiri, justru bukti gate bekerja). Panduan Indonesia ditulis sebagai `SKILL-ID.md` (SKILL.md upstream tidak ditimpa). Catatan: VM jalan sebagai root — butuh wrapper Chrome `--no-sandbox` (ada di `/tmp/mmx-test/chrome.sh`, ephemeral) |
| EffectCraft | ❌ SKIP | Bukan skill — aplikasi desktop ALPHA pengganti After Effects, tidak cocok untuk VM tanpa display |

**SELESAI — semua 6 repo baru TERINSTAL & TERVERIFIKASI (10 Des 2026,
22:55–23:13 WIB).** pengguna memberi kata "lanjut" eksplisit 10 Des 2026
22:54 WIB ("Ya udah install kan kita butuh"), dan ke-5 repo yang tertunda
kemudian di-install + di-render uji satu per satu — semuanya berhasil
dengan bukti render nyata di tabel di atas (tidak ada yang gagal; yang
ada hanya catatan pemakaian di masing-masing SKILL.md repo). Status
⏸ di seluruh dokumen ini sudah diubah menjadi ✅.

**Yang sudah terpasang sebagai efek samping (boleh dipakai semua skill):**
`uv` v0.13.13 di `~/.local/bin/uv`, dan Playwright Chromium
(chromium-1255 + chromium_headless_shell-1255) di `~/.cache/ms-playwright/`.

## Peta kebutuhan → skill

### 1. Video explainer Mra News
- **huashu-art-motion** ✅ (36 gaya seni + 9 grammar explainer ala
  Kurzgesagt/Vox/3Blue1Brown) — pilihan utama, SUDAH terbukti render di VM.
- **mg-styles-15** ✅ (15 gaya motion + soundtrack dari kode) —
  terverifikasi render 3 detik flat-vector (672.940 byte, 960×540
  30 fps). Catatan: font asli tidak ada di repo — render pakai font
  pengganti sampai file font asli dipasang (lihat SKILL.md repo).
- Pendukung: **Manim** (rumus/diagram jadi animasi halus),
  **motion-design-skill** (prinsip timing/easing),
  **WhisperX** (subtitle per kata).

### 2. Konten IG / video launch produk (Mra, Giwave)
- **cinetic** ✅ (film launch sinematik di atas Remotion, 192 motion
  pieces, director method, mode CPU `CINETIC_GL=swangle`) — terverifikasi
  render probe 3 detik (38.459 byte, 960×540 30 fps). WAJIB: arahkan
  TMPDIR ke disk sebelum render (/tmp VM hanya 512 MB).
- **anidoodle** ✅ (32 gaya doodle/hand-drawn — satu-satunya gaya
  gambar tangan di VM; launch-video kit + musik 21 genre dari kode) —
  terverifikasi render balon gaya Crayon 2 detik (deterministik).
- Pendukung: **motionite** (15 NxrStyle Remotion + QA deterministik),
  **Remotion Skills** (skill resmi), **three.quarks** (partikel),
  **react-postprocessing** (bloom/blur, finishing sinematik).

### 3. 15 gaya motion siap pakai
- **mg-styles-15** ✅ — flat vector, isometrik, cyberpunk HUD, synthwave,
  pixel art, liquid, dll. Masing-masing gaya punya prompt + source +
  soundtrack. Pipeline: halaman web → headless Chrome → ffmpeg jadi MP4.
  Wajib pakai env `MG_GPU_ARGS` SwiftShader + `MG_CHROME` (tanpa GPU
  render default gagal).

### 4. Riset / tiru animasi referensi
- **reanimate** ✅ — rekam animasi referensi (situs/mp4/gif/Lottie),
  bangun ulang dengan CSS/GSAP/three.js, bandingkan frame demi frame
  sampai cocok (2–5 ronde). Terverifikasi: jam virtual 51/51 frame,
  mismatch 0,00%. Pakai `--clock virtual` untuk hasil eksak.
- ⚠️ **Aturan hak cipta (penting untuk kerja brand Rialo/Fluton/
  PrismaX): meniru TIMING/EASING boleh; JANGAN menjiplak aset orang
  (font, gambar, kode).** README repo sendiri mengingatkan hal yang sama.
- Pendukung: **rea-video** (bedah video referensi shot-by-shot).

### 5. Cek kualitas — biar video tidak kelihatan "AI banget"
- **motionmaxxing** ✅ — gates G0–G5: G0 render ada & bergerak, G1
  keterbacaan bukti, G2 tidak ada >3 frame datar berurutan, G3 end hold
  ≤1,4 dtk & shot akhir ≤25% film, G4 satu hero per frame, G5 tanpa
  page chrome. Jalankan gates ini SETELAH render, SEBELUM video
  diserahkan. Terverifikasi pada film demo "Kestrel" 9 detik (G0/G1/G2/
  G4/G5 PASS; G3 FAIL karena cacat film demo sendiri — bukti gate
  bekerja). Catatan: masih early release, 1 commit, dan isinya lapisan
  kualitas — bukan alat produksi mandiri. Butuh wrapper Chrome
  `--no-sandbox` (VM jalan sebagai root).

### 6. Render / export akhir
- **Remotion Skills** (sudah ada, skill resmi) + **FFmpeg**
  (`ffmpeg-skill/` — 42 tool lokal, terverifikasi; `20-ffmpeg`) —
  export ke MP4 beneran. Semua skill rendering di atas bermuara ke sini.
- **Openverse** (SFX + musik gratis per scene), **librosa** (cari beat
  lagu, gerakan disesuaikan beat), **audiocraft** (musik/SFX),
  **Tweakpane** (atur nilai detail pakai slider saat tuning).

### 7. 3D / efek / pendukung lain (sudah ada)
- **Blender** (`skyzee-12-skills/blender-skills/`, 28 sub-skill) —
  teknik pro Blender; **three.js** + **react-postprocessing** (efek
  sinematik); **Lottie** (animasi ringan); **Muse video skills**
  (`dawei38-4-repos/` — perencanaan + prompt video AI); **editroom**,
  **OpenCut**, **editly** (edit video).

## Pipeline yang disarankan

```
1. PILIH GAYA    → mg-styles-15 (15 gaya) / huashu (36 gaya seni) /
                   anidoodle (32 gaya doodle) / motion-design-skill (prinsip)
2. BUAT         → cinetic (film launch) / huashu render.py /
                   mg-styles-15 harness / Manim (diagram)
3. GERAKKAN     → reanimate (tiru referensi, timing/easing saja) /
                   three.quarks (partikel) / react-postprocessing (finishing)
4. SUARA        → Openverse (SFX/musik gratis) / librosa (sinkron beat) /
                   audiocraft — JANGAN pakai ElevenLabs (butuh kunci, tidak ada)
5. CEK KUALITAS → motionmaxxing gates G0–G5 (wajib sebelum serah)
6. EXPORT       → Remotion + FFmpeg (MP4 h264, cek ffprobe + tonton frame awal)
```

Aturan dari pengguna yang tetap berlaku: frame pertama = thumbnail, jadi
pastikan frame 0 sudah bagus; teks blur-in bukan fade polos (aturan
Motionite); render harus deterministik (tanpa Math.random/Date.now).

## Batasan VM (berlaku untuk semua skill di atas)

- Ubuntu, Node v24.22.1, Python 3.12.3, ffmpeg 8.1.2, RAM ~7 GB,
  **tanpa GPU, tanpa display** → semua render CPU (mode `swangle` /
  SwiftShader di mana tersedia). Render panjang di 1080p lambat —
  test dulu di resolusi kecil.
- Chromium (Playwright) SUDAH terinstal di `~/.cache/ms-playwright/`
  sejak 10 Des 2026 — skill baru yang butuh headless Chrome bisa pakai
  ini, tidak perlu unduh ulang. (Catatan: reanimate memakai rev 1248;
  yang lain rev 1255 — keduanya ada di cache.)
- `/tmp` VM hanya tmpfs 512 MB — render WAJIB arahkan temp ke disk
  besar (mis. `mkdir -p .tmp && TMPDIR=$PWD/.tmp ...`), kalau tidak
  render gagal `ENOSPC: no space left on device` (kejadian di cinetic).
- mg-styles-15 WAJIB pakai env SwiftShader: `MG_GPU_ARGS="--use-gl=angle
  --use-angle=swiftshader --no-sandbox --disable-gpu-watchdog
  --disable-gpu-process-crash-limit"` + `MG_CHROME` ke binary Playwright
  (argumen GPU default repo gagal di VM tanpa GPU).
- VM jalan sebagai root — Chrome butuh flag `--no-sandbox`
  (motionmaxxing memakai wrapper `CHROME_PATH` ke Playwright Chromium;
  wrapper ada di `/tmp/mmx-test/chrome.sh`, ephemeral — buat ulang bila
  hilang, caranya ada di `SKILL-ID.md` motionmaxxing).
- reanimate: `npx skills add` HARUS pakai flag `-y` (tanpa itu menggantung
  di prompt konfirmasi); `bunx` tidak ada di VM — pakai `bun x`.
- `uv` tersedia di `~/.local/bin/uv` (v0.13.13).
- Jangan pakai kunci/API key apa pun untuk skill-skill ini
  (ElevenLabs, Codex image-gen, dll. — semuanya opsional dan tidak dipakai).

## Daftar path (semua skill animasi/video)

Batch baru (`okapi-fukugyo-animasi-2026-12-10/`):
`mg-styles-15/`, `cinetic/`, `anidoodle/`, `huashu-art-motion/`,
`reanimate/`, `motionmaxxing/`

Sudah ada (jangan install ulang):
- `nanajiang-20-repos/01-motion-design-skill/` — motion-design-skill
- `nanajiang-20-repos/03-remotion-skills/` — Remotion Skills
- `nanajiang-20-repos/10-react-postprocessing/` — react-postprocessing
- `nanajiang-20-repos/11-three-quarks/` — three.quarks
- `nanajiang-20-repos/12-tweakpane/` — Tweakpane
- `nanajiang-20-repos/15-manim/` — Manim
- `nanajiang-20-repos/17-openverse/` — Openverse
- `nanajiang-20-repos/18-librosa/` — librosa
- `nanajiang-20-repos/19-whisperx/` — WhisperX
- `nanajiang-20-repos/20-ffmpeg/` — FFmpeg
- `skyzee-12-skills/blender-skills/` — blender-skills (28 sub-skill)
- `ffmpeg-skill/` — 42 tool FFmpeg lokal
- Terkait: `motionite/`, `rea-video/`, `dawei38-4-repos/`,
  `okapi-fukugyo-14-repos/`, `editroom/`, `e1genqq-22-repos/`
  (OpenCut, editly, kdenlive, shotcut, mediabunny, PyAV, opencv).

Batch 25 Des 2026 (`okapi-fukugyo-animasi-2026-12-25/`, daftar 18 repo
@okapi_fukugyo, 14 sudah ada): `hyperframes/` (HeyGen, HTML ke MP4,
terverifikasi render), `react-three-fiber/` (pmndrs, terverifikasi kubus
3D), `rive/` (@rive-app/canvas, terverifikasi animasi .riv).
`huashu-motion/` sempat gagal cek risiko eksekusi, diinstall setelah
persetujuan eksplisit 25 Des, terverifikasi render MP4 1920x1080.
Keempatnya sudah diupload scrubbed ke kumpulan-skills
video-render-animasi/<nama-skill>/SKILL.md.
