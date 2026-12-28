# hyperframes — Skill (catatan lokal Bahasa Indonesia)

> Repo asli: https://github.com/heygen-com/hyperframes — lisensi Apache 2.0.
> Penulis: HeyGen (resmi). Versi terinstall di VM: 0.10.70 (paket npm `hyperframes`).
> Terinstall dan terverifikasi render MP4: 25 Desember 2026.

## Apa itu HyperFrames

Editor video AI open-source: **tulis HTML, render jadi video**. Komposisi
video dibuat sebagai halaman HTML/CSS/JS biasa, lalu CLI merendernya frame
demi frame memakai Chrome headless + FFmpeg menjadi MP4/WebM. Dirancang
untuk dikerjakan agent AI: ada perintah lint, check, snapshot, dan skills
bawaan untuk agent.

Cocok untuk: video launching produk, explainer, slideshow deck, video
sosial dari template HTML, remake video dari file video/audio.

## Cara pakai di VM

Lokasi install: `~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/hyperframes/`
(paket npm, bukan clone monorepo).

```bash
cd ~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/hyperframes

# buat proyek komposisi baru (non-interaktif, tanpa install skills global)
HYPERFRAMES_SKIP_SKILLS=1 ./node_modules/.bin/hyperframes init <nama> \
  --example blank --non-interactive --skip-skills --resolution portrait

# render ke MP4 (wajib dua env ini di VM, lihat catatan di bawah)
cd <nama>
TMPDIR=<folder-hyperframes>/.tmp \
HYPERFRAMES_BROWSER_PATH=<folder-hyperframes>/chrome-wrapper.sh \
  ../node_modules/.bin/hyperframes render
# hasil: renders/<nama>_<tanggal>.mp4
```

Perintah lain: `lint` (validasi komposisi), `check` (lint + runtime +
layout), `snapshot` (tangkap frame kunci jadi PNG), `catalog` (blok dan
komponen siap pakai), `capture` (tangkap website untuk bahan video),
`preview` (studio pratinjau), `beats`/`audio` (analisis musik).

Resolusi preset: landscape 1920x1080, portrait 1080x1920, square 1080x1080,
plus varian 4k/1440p.

## Catatan VM (penting, sudah terverifikasi)

- `/tmp` VM hanya 512 MB, render menolak jalan ("Low disk space").
  Selalu set `TMPDIR` ke folder di disk workspace (`.tmp` di folder ini).
- Chrome bawaan Playwright (`chromium-1255/chrome`) crash SIGABRT saat
  diluncurkan HyperFrames. Yang jalan: **chrome-headless-shell** dari
  Playwright lewat wrapper `chrome-wrapper.sh` di folder ini
  (`--no-sandbox --disable-dev-shm-usage --use-angle=swiftshader`),
  diarahkan dengan `HYPERFRAMES_BROWSER_PATH`.
- `hyperframes browser ensure` menolak `~/.cache` yang group-writable;
  tidak perlu dipakai selama wrapper di atas dipakai.
- Verifikasi 25 Des 2026: proyek `test-render` (blank, square) render
  100% selesai, MP4 20.527 byte di `test-render/renders/`.

## Batasan

- Render butuh Chrome headless + FFmpeg; di VM tanpa GPU memakai
  SwiftShader (software), jadi render panjang akan lambat.
- Fitur AI/audio tertentu memakai API key HyperFrames sendiri
  (`HYPERFRAMES_API_KEY`); jalur dasar HTML ke MP4 gratis dan lokal.
- Jangan masukkan data pribadi ke layanan cloud-nya; render lokal saja.
