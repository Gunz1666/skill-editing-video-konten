---
name: remotion
description: Engine video programatik dengan React — tulis video sebagai kode React, render ke MP4/GIF/WebM. Pakai saat butuh video motion-graphics deterministik dari kode (launch film, explainer, reel sosial), bukan dari editor timeline.
---

# Remotion — Engine Video Pakai React

- **Sumber:** https://github.com/remotion-dev/remotion
- **Dokumentasi:** https://www.remotion.dev/docs (skills AI: https://www.remotion.dev/docs/ai/skills)
- **Lisensi:** MIT (LICENSE upstream tersimpan di folder ini)
- **Status verifikasi:** DOKUMENTASI / PELENGKAP SAJA — sengaja TIDAK di-clone full, TIDAK diinstal di batch ini (lihat di bawah)

## Deskripsi

Remotion memungkinkan pembuatan video secara programatik dengan React: komponen React menjadi frame video, render deterministik ke MP4/WebM/GIF, ada Remotion Studio untuk preview, dukungan render cloud (Lambda), SSR, dan client-side rendering. Cocok untuk video yang dibuat dari data, template, dan otomatisasi.

## Perhatian duplikasi — Motionite sudah ada

**JANGAN duplikasi.** Remotion sudah tercakup jauh lebih lengkap di skill yang sudah ada:

- `~/workspace/custom-skills/motionite/` — **779 MB**, SKILL.md + 15 NxrStyle, 70 teknik motion dengan timing pasti, contoh kode kerja (`examples/`, `lib/anim.ts`), dan proses QA (ffprobe, −14 LUFS, contact sheet). Itu skill utama untuk membuat video Remotion.
- Folder `14-remotion` ini HANYA pelengkap dokumentasi: README + LICENSE upstream, plus pointer ke docs resmi dan ke Motionite.

Kalau mau membuat video Remotion, buka `~/workspace/custom-skills/motionite/SKILL.md` dulu, bukan folder ini.

## Cara pakai singkat

```bash
npx create-video@latest
# atau di proyek yang sudah ada:
npm install remotion @remotion/cli
npx remotion render src/index.ts <CompId> out/video.mp4 --codec=h264 --crf=18
npx remotion still src/index.ts <CompId> out/frame.png --frame=30
```

## Isi folder (12 KB — hanya dokumentasi)

- `README-upstream.md` — README resmi repo Remotion (diambil via raw.githubusercontent.com)
- `LICENSE-upstream.md` — lisensi MIT upstream
- `SKILL.md` — file ini

## Status verifikasi (jujur)

- **Repo upstream TIDAK di-clone:** ukuran repo menurut GitHub API **~4,4 GB** (size 4.477.088 KB, monorepo besar dengan banyak paket + contoh + aset). Clone full mentah-mentah boros dan berisiko; README/docs inti sudah cukup sebagai pelengkap Motionite.
- **Belum terverifikasi install/versi:** `npx remotion --version` / `npm view remotion` BELUM dijalankan. Saat batch ini berjalan, hasil kerja sebelumnya memicu pemberitahuan cek risiko eksekusi sistem, sehingga eksekusi package manager ditunda dan butuh persetujuan eksplisit pengguna sebelum dijalankan.
- **Yang masih butuh:** persetujuan pengguna bila mau verifikasi `npx remotion --version` atau membuat proyek test kecil; untuk pemakaian nyata, pakai Motionite yang sudah ada (sudah terinstal & terverifikasi sebelumnya).

## Satu kalimat

Bikin video dari kode React dengan Remotion (`npx create-video@latest`), tapi untuk kerja nyata di VM ini pakai skill Motionite yang sudah ada.

## Verifikasi 23 Nov 2026

- **TERINSTAL & TERVERIFIKASI (CLI, tanpa clone upstream).** Repo upstream TIDAK di-clone (sesuai instruksi, ~4,4 GB). Proyek uji `test-remotion/`: `npm install remotion@4.0.539 @remotion/cli@4.0.539` → **remotion@4.0.539**, **@remotion/cli@4.0.539** (250 paket, 245 MB). Test `./node_modules/.bin/remotion --version` → mencetak `@remotion/cli 4.0.539` + daftar perintah (studio/render/still/compositions/lambda/bundle/dll.), exit 1 karena `--version` saja tanpa perintah mencetak bantuan — versinya tetap terkonfirmasi dari baris pertama. Versi ini sama dengan pin di Motionite (`~/workspace/custom-skills/motionite/examples/package.json`: `"remotion": "4.0.539"`).
- **Catatan penting:** `npx remotion --version` GAGAL (`npm error could not determine executable to run`) — paket `remotion` sendiri tidak punya bin; begitu juga `npx -y @remotion/cli --version`. Cara benar: instal `@remotion/cli` lalu jalankan bin `remotion` dari `node_modules/.bin/`. Render video nyata (butuh Chrome/FFmpeg) BELUM diuji.
- Status lama "Belum terverifikasi install/versi" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
