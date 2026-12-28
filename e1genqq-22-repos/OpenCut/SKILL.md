# OpenCut — SKILL

> Sumber: https://github.com/OpenCut-app/OpenCut
> Asal daftar: postingan X @e1genqq "GTA 6 clips studio in 22 repos" (20 Nov 2026), repo #02 — "Edit clips on a timeline"
> Versi di repo ini: 0.1.0 (workspace, `Cargo.toml`); lisensi MIT
> Status clone: berhasil (`git clone --depth 1`, folder `.git` dihapus), ukuran ~1,1 MB

## Apa fungsinya

OpenCut adalah video editor gratis dan open source untuk web, desktop, dan mobile.
Fungsinya di pipeline pengguna: **edit klip di timeline** — tempat memotong,
menyusun, dan mengekspor klip pendek (Reels / TikTok / Shorts) setelah highlight
ditemukan dari VOD.

## Status penting — sedang ditulis ulang

Per README saat clone ini, OpenCut **sedang di-rewrite dari nol**. Yang dijanjikan
di versi baru:

- Editor API
- Plugin pihak ketiga (arsitektur plugin-first)
- Desktop, mobile, dan browser dari satu codebase (Rust core)
- MCP server (untuk AI agent)
- Headless mode (otomasi, batch rendering)
- Scripting tab langsung di editor

**Versi yang bisa dipakai hari ini adalah versi lama (classic):**
repo `opencut-app/opencut-classic`, dan situs https://opencut.app masih
menjalankan versi classic. Versi rewrite tinggal di https://new.opencut.app
sampai siap menggantikan yang lama.

Artinya: jangan andalkan repo ini untuk editing produksi hari ini. Pakai
opencut.app (classic) untuk edit manual, dan pantau versi baru terutama
**headless mode + MCP server + Editor API** — itu yang paling relevan untuk
pipeline otomatis pengguna (VOD → cari reaksi → potong → punch in → caption → kirim).

## Kapan dipakai

- Edit manual klip pendek di timeline (web/desktop/mobile), gratis tanpa langganan.
- Nanti, kalau rewrite selesai: otomatisasi batch rendering dan kontrol editor
  lewat API / MCP / scripting — cocok untuk pipeline Shorts otomatis.
- Bukan alat rekam (itu OBS Studio), bukan alat transkripsi (Whisper),
  bukan alat rakit klip via kode (Editly).

## Cara pakai minimal

### Pakai langsung (tanpa install)

1. Buka https://opencut.app (versi classic).
2. Import klip, potong di timeline, tambah caption, export.

### Jalankan dari source (versi rewrite, untuk developer)

Butuh [proto](https://moonrepo.dev/proto) dulu:

```sh
# Linux / macOS / WSL
bash <(curl -fsSL https://moonrepo.dev/install/proto.sh)
```

Lalu dari root repo:

```sh
proto use            # install tools yang dipin di .prototools
moon run web:dev     # localhost:5173
moon run api:dev     # localhost:8787
moon run desktop:dev # lihat apps/desktop/README.md
```

Catatan: repo ini **belum menerima kontribusi eksternal** selama arsitektur
rewrite masih dirancang (per README). Ikuti perkembangan lewat Discord
https://discord.gg/zmR9N35cjK atau issue GitHub.

## Contoh alur buat pengguna

1. VOD gameplay direkam di OBS Studio.
2. Highlight + transkrip dicari pakai Whisper / AI Shorts Generator.
3. Klip mentah dipotong dan disusun di OpenCut (classic, di opencut.app).
4. Caption ditambah, export vertikal 9:16 untuk Reels/TikTok/Shorts.
5. Nanti (rewrite rilis): langkah 3–4 bisa diotomasi via headless mode / Editor API.

## Catatan buat pengguna

- Repo ini kecil (1,1 MB, depth 1) karena ini codebase rewrite yang masih awal,
  bukan editor lengkap yang siap build.
- Tidak ada install/build/test yang dijalankan di VM ini — dokumentasi saja.
- Sponsor utama yang tercantum: fal.ai (model generatif gambar/video/audio).
- Lisensi MIT — bebas dipakai, termasuk untuk konten komersial.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (clone 1,1 MB, v0.1.0, MIT) — repo sedang ditulis ulang dari nol; versi yang bisa dipakai hari ini adalah versi klasik di opencut.app. Editor video web open-source (bukan CLI), jadi tidak diuji render di VM. Janji rewrite: Editor API, plugin, MCP server, mode headless.
