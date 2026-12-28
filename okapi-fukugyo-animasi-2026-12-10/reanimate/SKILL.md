# reanimate

> **STATUS (10 Des 2026, 23:08 WIB): TERINSTAL & TERVERIFIKASI.**
> Install via `npx skills add` BERHASIL (persetujuan eksplisit pengguna 10 Des 2026
> 22:54 WIB: "Ya udah install kan kita butuh"). Test nyata capture → rebuild →
> compare BERHASIL: jam virtual 0,00% mismatch, timing 0 detik (PASS penuh);
> jam realtime 0,34% mismatch (PASS piksel, timing FAIL tipis karena jitter jam
> nyata — pakai `--clock virtual` untuk hasil eksak). Bukti di
> `verifikasi-test-2026-12-10/`. Catatan hak cipta di bawah tetap berlaku.

## Apa itu

reanimate adalah skill (Claude Code / Agent Skills) untuk merekayasa balik animasi
dari referensi, lalu membangun ulang animasi itu di kode sendiri:

1. **Record** — merekam referensi di headless browser (viewport & frame rate tetap):
   video, frame bernomor, semua animasi CSS & Web Animations API yang ditemukan,
   dan posisi elemen terpilih di setiap frame. Untuk canvas/WebGL, ia juga melacak
   panggilan GPU (shader, uniform, draw call, scene three.js) dengan jam virtual
   sehingga setiap capture identik.
2. **Spec** — satu baris per elemen per properti: start, durasi, dari → ke, easing, stagger.
3. **Build** — menulis animasi dengan stack yang sudah dipakai proyek: CSS, Framer
   Motion, GSAP, three.js.
4. **Verify** — merekam ulang hasil buatan dengan cara yang sama, membandingkan
   timing, easing, dan piksel, lalu membuat lembar perbandingan side-by-side.
5. **Repeat** — memperbaiki perbedaan terbesar dan merekam lagi, biasanya 2–5 ronde.

Sumber referensi bisa: situs live, rekaman layar, file mp4, gif, atau file Lottie.

## Sumber & lisensi

- Repo: https://github.com/NiazMorshed2007/reanimate
- Pembuat: Niaz Morshed
- Lisensi: **MIT** (Copyright (c) 2026 Niaz Morshed) — lihat `LICENSE`.
- Bintang GitHub: 3.689 (per riset 10 Des 2026). Dibuat 29 Okt 2026.
- Isi skill yang diinstal hanya `skills/reanimate/` (SKILL.md, references/, scripts/).
  Folder `site/` adalah website contoh, bukan bagian skill.

## Langkah install (SELESAI — 10 Des 2026 23:07 WIB)

Perintah resmi dari README, dijalankan setelah persetujuan eksplisit pengguna:

```sh
npx -y skills add NiazMorshed2007/reanimate -g -a claude-code -y
```

Hasil: `status: installed`, `path: /home/hatch/.claude/skills/reanimate`,
`scope: global`, `agents: [Claude Code]`, `mode: copy`,
hash `5c7f0f2362037d5a45ae799c54ae427631d797c2b8ce0c32cdfde111883b3e1c`.
Isi skill yang terinstal: `SKILL.md`, `references/`, `scripts/` (termasuk
`capture.ts`, `compare.ts`, `easing.ts`, `frames.ts`, `gl.ts`).

**PENTING — dua jebakan saat install di VM ini:**
- Tanpa flag `-y`, perintah `npx skills add` TERGANTUNG di prompt konfirmasi
  (stdin bukan TTY → menunggu selamanya, 0% CPU, tanpa output). Selalu pakai `-y`.
- `setup.sh` memanggil `bunx`, tapi `bunx` TIDAK ada di `/opt/hatch-image/bin/`
  (hanya `bun`). Solusi: `bun x playwright install chromium` — mengunduh
  Chromium rev 1248 (headless shell 156.0.8078.4, ~120 MiB) ke
  `~/.cache/ms-playwright/chromium_headless_shell-1248`. Cache lama
  chromium-1255 tidak cocok dengan Playwright 1.64.1 (butuh rev 1248).

**Audit keamanan skills.sh saat install** (bukan temuan baru — sudah dicek):
Socket 1 alert "gptSecurity" (CRITICAL warn) + Snyk MEDIUM 1 issue. Isi
alert Socket: setup mengunduh executable tooling (ffmpeg statis + Chromium
Playwright) yang sumber/integritasnya tidak bisa diverifikasi dari skill —
itu memang perilaku normal yang didokumentasikan README; tidak ada bukti
pencurian kredensial atau exfiltrasi. Unduhan yang terjadi saat install/test:
Chromium 1248 + ffmpeg statis via `bun install` + `ffmpeg-static` — semuanya
dari sumber resmi (Playwright/npm), tanpa `curl|bash` dari sumber tak dikenal.

Setelah itu, di Claude Code:

```text
/reanimate the hero entrance on https://example.com, into components/Hero.tsx
/reanimate this loader, 0:03 to 0:05 of ~/Downloads/loader.mov
/reanimate the card hover in this gif, match it exactly
```

### Prasyarat (sudah dicek di VM ini)

- Bun 1.1+ — **ada**: `/opt/hatch-image/bin/bun`, versi **1.4.4**.
- Node **v24.22.1**, Python 3.12.3, ffmpeg 8.1.2.
- Disk kosong: **103 GB** (`/home/hatch`, 31% terpakai).
- Saat pertama jalan, skill mengunduh ffmpeg statis ke folder skill + Playwright
  Chromium (~250 MB) ke cache Playwright — itu normal.
- Chromium **sudah terinstal untuk Playwright 1.64.1: rev 1248**
  (`~/.cache/ms-playwright/chromium-1248` + `chromium_headless_shell-1248`,
  headless shell 156.0.8078.4). Cache lama rev 1255 tidak cocok. Kalau perlu
  install ulang: `bun x playwright install chromium` (jangan `bunx` — tidak ada
  di PATH VM ini).

## Cara pakai

- Default: hanya **gerakan** yang dicocokkan (trigger, urutan, stagger, timing
  dalam 80 ms, keluarga easing, jarak) — tampilan diserahkan ke kita.
- `"match it exactly"` / `"pixel-perfect"`: plus font, ukuran, warna, spasi, aset;
  target ≤ 2% rata-rata piksel tidak cocok.
- `"clone X and add Y"`: bagian klon tetap pada level di atas, tambahan Y dipisah.
- Opsi: `--gl` untuk melacak WebGL/WebGPU/canvas 2D; `--clock virtual` untuk jam
  virtual frame-by-frame (frame eksak, `Math.random` di-seed); `--assets` untuk
  menyimpan model, tekstur, dan script.
- Batasan (dari README): halaman di balik login, YouTube, dan Loom tidak bisa
  direkam langsung — beri rekaman layar. Spring fisika hanya difit dari overshoot
  & settle time, bukan dibaca dari sumber. Canvas di dalam iframe butuh URL
  iframe-nya sendiri.

## Status verifikasi (10 Des 2026 23:08 WIB — TERVERIFIKASI)

- **Clone repo: BERHASIL** — `git clone --depth 1 https://github.com/NiazMorshed2007/reanimate`
  ke folder ini, exit code 0.
- **Install via `npx skills add`: BERHASIL** — `status: installed`,
  `/home/hatch/.claude/skills/reanimate` (copy, global, Claude Code).
- **Dependensi script: BERHASIL** — `bun install` di `skills/reanimate/scripts/`
  (playwright 1.64.1, pixelmatch, pngjs, ffmpeg-static); Chromium rev 1248
  terunduh ke `~/.cache/ms-playwright/`; ffmpeg statis tersedia.
- **Test nyata capture → rebuild → compare: BERHASIL** — subjek test: animasi
  CSS 3 kartu (rise + stagger, buatan sendiri di `/tmp/reanimate-test/`,
  bukan aset orang lain), viewport 800x600, durasi 2000 ms, `--track ".card"`,
  renderer SwiftShader (tanpa GPU, sesuai harapan).
  - Jam virtual (`--clock virtual`): capture ref + clone masing-masing 51 frame
    @25 fps; compare **51/51 frame, mean mismatch 0,00% (batas 2,0%) → PASS**,
    **timing error 0 detik (batas 0,08 dtk) → PASS**, offset 0.
    Video hasil: `verifikasi-test-2026-12-10/ref-jam-virtual-video.mp4`
    (H.264, 800x600, 2,04 dtk, 16.425 byte).
  - Jam realtime (jam nyata): capture ref + clone masing-masing 55 frame @25 fps;
    compare 53/55 frame, **mean mismatch 0,34% → PASS piksel**, tapi timing
    FAIL tipis (start −0,08 dtk, end −0,12 dtk; batas 0,08 dtk) karena jitter
    jam nyata (offset −2 frame) — bukan karena rebuild salah (file HTML
    referensi dan clone identik). **Pakai `--clock virtual` untuk hasil eksak.**
  - Video jam realtime: `verifikasi-test-2026-12-10/ref-video.webm`
    (VP9, 800x600, 4,08 dtk, 64.780 byte).
  - Laporan lengkap: `verifikasi-test-2026-12-10/compare-*-report.md/.json`.
- **Yang sudah terbukti:** `npx skills add` berhasil, Chromium terunduh,
  `capture.ts`/`compare.ts` jalan di VM tanpa GPU (SwiftShader), dan
  perbandingan frame mencapai 0,00% mismatch dengan jam virtual.
- **Yang belum diuji:** `--gl` (WebGL/WebGPU trace), Lottie/gif/mp4 sebagai
  sumber, dan capture situs live (butuh URL contoh; test ini hanya file lokal).

## Batasan VM

- Tanpa GPU — render memakai SwiftShader (CPU), lebih lambat tapi piksel sama
  di semua mesin (menurut README). Opsi `--gpu hardware` tidak berlaku di VM ini.
- Tanpa display — semua jalan headless via Playwright Chromium.
- RAM ~7 GB; Chromium + ffmpeg statis ~250 MB unduhan pertama.

## ⚠️ Catatan hak cipta — WAJIB DIBACA

Skill ini **meniru animasi referensi**. Aturan untuk semua kerja brand
(Rialo, Fluton, PrismaX, dan proyek lain):

- **BOLEH** meniru **timing, easing, dan pola gerakan** dari animasi referensi.
- **JANGAN** menjiplak aset milik orang lain: font, gambar, logo, video, atau kode
  sumber dari situs referensi. Aset-aset itu tetap milik pemiliknya.
- README repo sendiri menegaskan: *"Fonts, images and code from another site
  still belong to their owners; make sure you may use what you copy."*
- Contoh-contoh di repo (Vercel, Stripe, Clerk, dll.) adalah studi teknik,
  bukan afiliasi atau dukungan dari perusahaan-perusahaan tersebut; semua
  merek dagang milik pemiliknya.
