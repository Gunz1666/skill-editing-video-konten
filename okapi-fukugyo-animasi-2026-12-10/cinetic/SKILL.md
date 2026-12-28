# cinetic — Skill

## Apa itu

**cinetic** (cinema + kinetic) adalah agent skill untuk membuat film launch sinematik,
video update, teaser, dan motion design dari kode, di atas **Remotion**.
Bukan sekadar merangkai komponen animasi: skill ini memberi agen metode seorang
sutradara — cerita dulu (siapa mau apa, belokan, payoff), lalu konsep, lalu beats
(satu beat baru tiap 0,8–2,2 detik; satu dunia per film; setiap transisi membawa
objek yang sedang ditonton).

Isi skill:

- **Metode sutradara** (`skills/cinetic/SKILL.md` + `references/`): film grammar,
  format, dunia grafis, tipografi, taste guide, sound design, dan rubrik 20 poin.
- **Motion library 192 pieces siap pakai** (`kit/src/kit/library/`), dicari lewat
  `frames.mjs library` berdasarkan job/mood/kata bebas.
- **Remotion kit** yang terlihat premium secara default: kinetic type, kamera 3D,
  blok 3D, product UI, transisi, imagery, sound.
- **Alat ukur**: `frames.mjs sheet` (36 frame beku dalam satu still),
  `strip`, `joins`, `motion` (deteksi pop/dead stop/stepping/stillness),
  `check` (pace, hold, frame kosong, crowding, ending), plus rubrik 20 poin.
- **Aset berlisensi jelas**: SFX + musik dari Mixkit (Mixkit Free License) dan
  Kevin MacLeod / incompetech.com (CC BY 4.0); logo dari Simple Icons (CC0);
  ikon Lucide (ISC); font SIL OFL via Fontsource. Tidak ada audio yang disimpan
  di repo — film mengunduh file yang dipakai saat dibuat.

## Sumber

- Repo: https://github.com/Leonxlnx/cinetic
- Lisensi: **MIT**, copyright (c) 2026 Leonxlnx
- Rilis saat instalasi: clone `--depth 1` dari `main`, 10 Des 2026
  (klaim riset: 1.755 bintang, 1.182 commit, paling aktif dirawat)
- Cara install resmi: `npx skills add Leonxlnx/cinetic`, atau plugin marketplace
  Claude Code, atau manual (clone lalu salin `cinetic/skills/cinetic`).

## Langkah install yang dipakai

1. `mkdir -p ~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-10/cinetic`
2. `git clone --depth 1 https://github.com/Leonxlnx/cinetic`
   → clone berhasil, isi repo ada di `cinetic/` (subfolder hasil clone).
3. Baca `README.md` dan `docs/setup.md` (hanya dibaca, tidak dieksekusi).

**Persetujuan pengguna diterima 10 Des 2026 22:54 WIB ("Ya udah install kan kita
butuh") — instalasi & verifikasi DILANJUTKAN dan SELESAI hari itu juga:**

- `cd cinetic/skills/cinetic/kit && npm ci` — BERHASIL (279 paket, ~3 menit).
- `npx tsc --noEmit` — BERHASIL, exit 0, tanpa error.
- Playwright/Chromium: TIDAK perlu install — `~/.cache/ms-playwright/`
  sudah berisi `chromium-1255` + `chromium_headless_shell-1255`.
- Film probe dibuat: `node scripts/new-film.mjs <folder>/probe-film --name Probe
  --no-install` (node_modules probe-film di-symlink ke node_modules kit,
  package.json sama persis, jadi tidak perlu `npm ci` kedua).
- `node scripts/frames.mjs sheet` — BERHASIL → `probe-film/out/main-sheet.png`
  (104.382 byte, PNG 1920×1080).
- `node scripts/frames.mjs render --muted` (mode CPU `CINETIC_GL=swangle`) —
  BERHASIL → `probe-film/out/main-preview.mp4` (38.459 byte, H.264 960×540,
  30 fps, 90 frame, durasi 3,000 detik, video-only).
- `node scripts/frames.mjs check out/main-preview.mp4 --silent` — jalan
  (exit 0); satu catatan FIX "dead holds: 30% frame masih diam" itu WAJAR
  karena film probe masih kosong (belum ada beats/motion) — bukan kegagalan
  instalasi.

**Catatan penting VM: `/tmp` hanya tmpfs 512 MB dan sempat penuh — render
pertama GAGAL dengan `ENOSPC: no space left on device`. Solusinya: arahkan
temp ke disk besar sebelum render:**

```bash
mkdir -p .tmp && TMPDIR=$PWD/.tmp CINETIC_GL=swangle node scripts/frames.mjs render
```

Pakai pola ini untuk semua render cinetic di VM ini.

## Cara pakai

Prasyarat (VM karakter sudah memenuhi): Node 22+ (VM: v24.22.1 ✓),
ffmpeg 6+ dengan ffprobe (VM: 8.1.2 ✓). Remotion sudah terpasang &
terverifikasi di VM. **Skill ini SUDAH TERINSTAL & TERVERIFIKASI**
(10 Des 2026, bukti di bawah).

Film pertama untuk cek mesin (dari `docs/setup.md`):

```bash
node ~/.claude/skills/cinetic/kit/scripts/new-film.mjs ~/films/probe --name Probe
cd ~/films/probe
node scripts/frames.mjs sheet        # out/main-sheet.png: 36 frame film kosong
node scripts/frames.mjs render       # out/main-preview.mp4 setengah ukuran
```

Kalau sheet ter-render, mesin siap. Minta film ke agen; agen akan scaffold
proyeknya sendiri dengan cara yang sama (`BRIEF.md` → `BEATS.md` → bangun
per section → ambil sound/musik berlisensi → ukur dengan `motion`/`check` →
skor rubrik → render master → tulis `CREDITS.md`).

Perintah ukur & render lainnya:

```bash
node scripts/frames.mjs motion      # ukur pop / dead stop / stepping / stillness
node scripts/frames.mjs check       # ukur pace, hold, frame kosong, crowding, ending
node scripts/sfx.mjs roles          # daftar SFX terkurasi per peran
node scripts/sfx.mjs shortlist --mood "<dunia film>"
node scripts/sfx.mjs music <id>     # musik latar + catatan lisensi
node scripts/sfx.mjs credits > CREDITS.md
```

## Mode CPU (VM tanpa GPU — WAJIB)

VM karakter tanpa GPU dan tanpa display. Render pakai CPU:

```bash
CINETIC_GL=swangle node scripts/frames.mjs render
```

Satu render dalam satu waktu, preview setengah ukuran (default), dan untuk
final panjang dipecah per bagian lalu digabung (`--range ... --out ...`,
`frames.mjs audio`, `frames.mjs mux`). `CINETIC_CONCURRENCY` (default 2)
mengatur paralelisme frame.

## Status verifikasi

- **Status: TERINSTAL & TERVERIFIKASI — 10 Des 2026.**
- Persetujuan eksplisit pengguna: 10 Des 2026 22:54 WIB
  ("Ya udah install kan kita butuh").
- `npm ci` di `cinetic/skills/cinetic/kit`: BERHASIL (279 paket).
- `npx tsc --noEmit`: BERHASIL, exit 0.
- Chromium headless sudah ada di `~/.cache/ms-playwright/` (chromium-1255).
- **Bukti render nyata (film probe, folder `probe-film/`):**
  - `probe-film/out/main-sheet.png` — 104.382 byte, PNG 1920×1080
    (36 frame beku dalam satu still).
  - `probe-film/out/main-preview.mp4` — 38.459 byte, H.264 960×540,
    30 fps, 90 frame, durasi 3,000 detik (ffprobe, video-only/muted).
  - `frames.mjs check` jalan, exit 0 (catatan "dead holds" wajar untuk
    film probe kosong).
- Perintah render WAJIB di VM ini (tanpa GPU, `/tmp` kecil):
  `mkdir -p .tmp && TMPDIR=$PWD/.tmp CINETIC_GL=swangle node scripts/frames.mjs render`
  — tanpa `TMPDIR` render gagal `ENOSPC: no space left on device`.

## Batasan VM

- Tanpa GPU, tanpa display → render CPU (`CINETIC_GL=swangle`), lebih lambat.
- **`/tmp` VM hanya tmpfs 512 MB — WAJIB set `TMPDIR=$PWD/.tmp` sebelum
  render** (lihat "Langkah install yang dipakai"), kalau tidak render gagal
  `ENOSPC: no space left on device`.
- Rendering berat: satu render dalam satu waktu, preview setengah ukuran dulu.
- Butuh akses jaringan saat membuat film (unduh sound/musik/logo berlisensi);
  rendering sendiri bisa offline.
- Remotion punya lisensi sendiri: gratis untuk individu dan perusahaan sampai
  3 orang; perusahaan lebih besar butuh lisensi Remotion.
- Jangan sentuh folder repo lain; jangan install EffectCraft (bukan bagian tugas ini).
