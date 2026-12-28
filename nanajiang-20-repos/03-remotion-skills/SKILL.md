# Remotion Skills (resmi)

- **Nama:** Remotion Agent Skills (`@remotion/skills`)
- **Sumber:** https://github.com/remotion-dev/skills
- **Versi:** 4.0.545
- **Lisensi:** Lisensi Remotion — lihat https://www.remotion.dev/docs/license (Remotion memakai lisensi komersial; gratis untuk pemakaian tertentu, berbayar untuk perusahaan. Tidak ada file LICENSE di clone ini; detail di skill `/remotion-license`.)
- **Tanggal disimpan:** 2026-11-23
- **Ukuran folder:** 1,8M (clone `--depth 1`)

## Deskripsi

Kumpulan 13 skill resmi dari Remotion untuk AI agent (Claude Code, Codex, Cursor, Kimi Code, OpenCode) yang mendefinisikan best practice bekerja di proyek Remotion — framework video berbasis React (tulis video sebagai kode, render ke MP4).

## Isi folder

13 skill lengkap di `skills/`, masing-masing dengan `SKILL.md`:

| Skill | Guna |
|---|---|
| `remotion-best-practices` | Mencakup semua skill lain; pakai ini kalau ragu |
| `remotion-create` | Buat proyek/komposisi Remotion baru |
| `remotion-markup` | Best practice markup React: komposisi, animasi, layout, tipografi, media, audio, font, timing |
| `remotion-studio` | Buka Studio untuk preview video |
| `remotion-render` | Render ke video atau still |
| `remotion-maps` | Animasi peta: rute, marker, Mapbox/MapLibre/MapTiler, GeoJSON, flyover 3D CesiumJS |
| `remotion-captions` | Caption/subtitle |
| `remotion-saas` | Arsitektur app/SaaS berbasis Remotion |
| `remotion-interactivity` | Membuat kode Remotion bisa diedit di Studio |
| `remotion-docs` | Cari & ambil halaman dokumentasi Remotion sebagai Markdown |
| `remotion-license` | Info lisensi, FAQ, tempat beli lisensi |
| `remotion-upgrade` | Upgrade Remotion + package terkait + skill ini |
| `remotion-multimedia` | Multimedia browser dengan Mediabunny (metadata video/audio) |

## Cara pakai

Di dalam proyek Remotion:

```bash
npx remotion skills add
```

Kalau Remotion belum terinstal di proyek:

```bash
npx skills add remotion-dev/skills
```

Atau saat membuat proyek baru:

```bash
npx create-video@latest --skills
```

Contoh prompt: `/remotion-create Make a promo video for a record store`, `/remotion-markup Create an animated title card using Inter.`, `/remotion-render`.

## Catatan duplikasi — Motionite

**Jangan duplikasi isi `~/workspace/custom-skills/motionite/`.** Folder motionite (779M) sudah berisi skill Remotion + Motionite (Remotion motion graphics, 15 NxrStyle, 70 teknik) yang dipelajari 2026-11-20. Remotion Skills ini adalah **pelengkap resmi** dari tim Remotion sendiri: isinya instruksi best-practice untuk agent (kapan memakai tiap skill, cara render, cara upgrade), BUKAN template motion graphics. Pakai keduanya berdampingan: skill ini untuk cara kerja & best practice Remotion, motionite untuk gaya/teknik motion graphics.

## Status verifikasi

**TERVERIFIKASI RENDER NYATA (23 Des 2026)** — 13 skill lengkap tersimpan, dan uji render proyek Remotion kecil di VM berhasil: video 540x960 9:16, 30 fps, 6 detik (`~/workspace/proactivity/remotion-11-skill-uji-23des/uji-11-skill.mp4`), memakai Remotion 4.0.539 yang sudah terinstall di Motionite, frame dicek visual. Pemetaan 11 skill motion graphics dari video Muhammad Ihsan ada di `pemetaan-11-skill.md` pada folder yang sama. Tidak butuh API key. (Perhatian: jangan jalankan script `scripts/*.ts` di folder ini tanpa persetujuan. Clone versi terbaru v4.0.551 gagal security check sistem 22 Des 2026 dan dihapus; update ke versi itu butuh izin eksplisit pengguna.)

## Yang masih butuh

- Cek lisensi Remotion di https://www.remotion.dev/docs/license sebelum dipakai untuk proyek komersial.
