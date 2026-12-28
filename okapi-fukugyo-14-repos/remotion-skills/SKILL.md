# Remotion Skills — Skill

> Sumber: https://github.com/remotion-dev/skills
> Versi di folder ini: **4.0.546** (`package.json` + frontmatter tiap `SKILL.md`)
> Ukuran: **1,5 MB** (clone `--depth 1`, 24 Nov 2026, `.git` dihapus)
> Status: **TERVERIFIKASI FUNGSIONAL (24 Nov 2026)** — `remotion skills add` jalan, proyek contoh di-scaffold + di-render jadi mp4 (lihat "Status verifikasi")

## Apa ini — BUKAN library Remotion

Ini adalah **repo skill RESMI dari Remotion** — kumpulan [Agent Skills](https://agentskills.io/home) (instruksi Markdown) yang mengajari AI agent cara membuat video dengan Remotion. Isinya BUKAN kode library Remotion itu sendiri, melainkan 13 skill:

- `SKILL.md` per skill: frontmatter (`name`, `description`, `version`) + instruksi singkat + pointer ke `REFERENCE.md`
- `REFERENCE.md`: panduan detail (tersimpan di dalam `remotion-best-practices/<nama-skill>/`)
- `agents/openai.yaml`: metadata untuk agent OpenAI (Codex dkk.)
- `assets/remotion-icon.svg`: ikon skill

Dipakai oleh: Claude Code, Codex, Cursor, Kimi Code, OpenCode — dan oleh karakter di VM ini (membaca skill-nya langsung).

## Daftar 13 skill

| # | Skill | Fungsi |
|---|-------|--------|
| 1 | `remotion-best-practices` | **Router utama** — memuat semua skill lain; pakai ini kalau ragu skill mana yang dipakai |
| 2 | `remotion-create` | Buat proyek/komposisi Remotion baru (`npx create-video@latest --yes --blank`) |
| 3 | `remotion-markup` | Best practice menulis markup React Remotion: komposisi, animasi, layout, tipografi, media, efek, audio, font, timing (59 file, paling besar) |
| 4 | `remotion-studio` | Buka Studio untuk preview video di browser |
| 5 | `remotion-render` | Render video/still, atau export timeline OpenTimelineIO (`npx remotion render`) |
| 6 | `remotion-maps` | Animasi peta: rute, marker, Mapbox/MapLibre/MapTiler, GeoJSON, flyover 3D CesiumJS |
| 7 | `remotion-captions` | Caption/subtitle: transkripsi, tampilkan, animasikan (SRT, Whisper) |
| 8 | `remotion-saas` | Arsitektur aplikasi/SaaS berbasis Remotion (`<Player>`, Lambda, Vercel, Express) |
| 9 | `remotion-interactivity` | Buat markup bisa diedit/diseleksi di Studio |
| 10 | `remotion-docs` | Cari + ambil halaman dokumentasi Remotion sebagai Markdown |
| 11 | `remotion-license` | Info lisensi, FAQ, syarat, tempat beli lisensi (butuh Remotion **≥ 4.0.540**) |
| 12 | `remotion-upgrade` | Upgrade Remotion, paket terkait, paket Mediabunny, dan skill ini |
| 13 | `remotion-multimedia` | Multimedia di browser via Mediabunny: metadata, trim, crop video/audio |

## Cara pakai

Di dalam proyek Remotion (cara resmi dari README upstream):

```bash
npx remotion skills add            # di dalam proyek Remotion
npx skills add remotion-dev/skills # kalau Remotion belum terinstal di proyek
gh skill install remotion-dev/skills
npx create-video@latest --skills   # proyek baru langsung dengan semua skill
```

Di VM ini (baca langsung, tanpa instalasi):

```bash
# Baca router-nya dulu — dia yang mengarahkan ke skill yang tepat
cat ~/workspace/custom-skills/okapi-fukugyo-14-repos/remotion-skills/skills/remotion-best-practices/SKILL.md
# Panduan detail tiap skill ada di:
ls ~/workspace/custom-skills/okapi-fukugyo-14-repos/remotion-skills/skills/remotion-best-practices/*/REFERENCE.md
```

## Cara kerja skill (alur yang dianjurkan upstream)

1. **Buat video** → `remotion-create` (scaffold proyek, lalu isi markup)
2. **Tulis markup** → `remotion-markup` (komposisi, animasi, layout, teks)
3. **Preview** → `remotion-studio` (buka Studio, biarkan jalan selama bekerja)
4. **Render** → `remotion-render` (hanya kalau pengguna minta eksplisit: "Render videonya")
5. **Butuh yang spesifik** → `remotion-captions` / `remotion-maps` / `remotion-multimedia` / `remotion-saas` / `remotion-docs` / `remotion-upgrade` / `remotion-license`
6. **Ragu** → mulai dari `remotion-best-practices` (router)

Aturan penting dari skill ini: jangan render kalau pengguna tidak minta eksplisit; buka Studio dulu sebelum menulis/mengubah komposisi supaya pengguna bisa melihat perubahan; jangan timpa perubahan pengguna di luar percakapan tanpa konfirmasi.

## Kapan dipakai (pipeline pengguna)

- Membuat video promo/teaser Mra News dengan Remotion (pengganti/pelengkap template ffmpeg) — kartu berita, animasi teks, transisi antar scene
- Membuat video motion lain (intro, bumper, lower-third, animasi logo)
- Mencari cara resmi Remotion untuk satu kebutuhan (pakai `remotion-docs` sebelum menebak API)
- Upgrade Remotion di VM (pakai `remotion-upgrade`, bukan instal manual)

## Hubungan dengan skill Remotion yang sudah ada di VM

- `nanajiang-20-repos/03-remotion-skills/` — skill Remotion (resmi) dari batch nanajiang, versi lebih lama
- `nanajiang-20-repos/14-remotion/` — engine/library Remotion
- `motionite/` — Remotion motion graphics (15 NxrStyle, 70 teknik) + contoh proyek yang masih bisa di-render
- **Repo ini (remotion-dev/skills v4.0.546) adalah sumber upstream yang sama** dengan `03-remotion-skills`, hanya lebih baru. Kalau ada yang bertentangan, versi ini yang berlaku.

## Batasan

- **Skill ini hanya instruksi (Markdown), bukan program.** Skill tidak me-render video sendiri — tetap butuh proyek Remotion + Node.js + Chrome headless untuk render.
- **Versi CLI di VM vs skill — DIUJI, TIDAK ADA MASALAH:** CLI lokal Motionite = **4.0.539**, skill ini **4.0.546** (selisih 7 patch). Uji render silang 24 Nov 2026: komposisi contoh yang sama di-render 2× — sekali dengan CLI proyek test (4.0.546) dan sekali dengan CLI Motionite (4.0.539) — **keduanya sukses 90/90 frame**, output identik spesifikasinya (h264, 720×720, 30 fps, tepat 3,000 dtk, 43.490 byte). Jadi selisih versi TIDAK menimbulkan masalah untuk render. Catatan: `create-video@4.0.539` ternyata tetap menginstal Remotion 4.0.546 (versi terbaru) di proyek baru — jadi pin versi create-video tidak mem-pin versi Remotion yang terinstal. Skill `remotion-license` (butuh ≥ 4.0.540) berlaku penuh di proyek test (4.0.546); di proyek Motionite (4.0.539) skill itu belum sepenuhnya berlaku sampai CLI di-upgrade (lihat `remotion-upgrade`) — tapi upgrade TIDAK mendesak karena render jalan normal.
- **Remotion CLI tidak ada di PATH global** — hanya ada di dalam proyek Motionite (`node_modules/.bin/remotion`). Untuk proyek baru, install dulu (`npx create-video@latest` atau `npm i @remotion/cli`).
- **Lisensi:** repo ini tidak membawa file LICENSE sendiri; ikut ketentuan Remotion. Klaim postingan: gratis untuk tim sampai 3 orang — cek `remotion-license` sebelum pemakaian komersial.
- **Studio butuh browser** — preview visual hanya bisa dicek lewat browser, bukan dari terminal.

## Status verifikasi — 24 Nov 2026

- **Clone `--depth 1` BERHASIL** (24 Nov 2026): 1,5 MB, `.git` dihapus. 13 folder skill, masing-masing ada `SKILL.md` (frontmatter lengkap, versi 4.0.546) + `agents/openai.yaml` + `assets/remotion-icon.svg`. 13 file `REFERENCE.md` terkonfirmasi ada (12 di bawah `remotion-best-practices/`, 1 di `remotion-markup/remotion-maps/`). `README.md` + `package.json` dibaca penuh.
- **Remotion CLI lokal TERVERIFIKASI:** `motionite/examples/node_modules/.bin/remotion --version` → `@remotion/cli 4.0.539`. Node v24.22.1, npm 10.9.4.
- **✅ `npx remotion skills add` BERHASIL** (24 Nov 2026, setelah persetujuan eksplisit pengguna 14:41 WIB atas cek risiko eksekusi): dijalankan di proyek test baru — exit 0, "Done!". Ke-13 skill terinstal di `test-project/.agents/skills/` (1,5 MB), masing-masing `SKILL.md` v4.0.546. Satu catatan: "skipped: Hermes Agent (project directory not found)" — Hermes tidak terkonfigurasi di proyek ini, bukan kegagalan.
- **✅ Scaffold proyek contoh BERHASIL** (24 Nov 2026): `npx create-video@4.0.539 --yes --blank --no-tailwind .` di `test-project/` — 337 paket terinstal dalam 54 dtk. Catatan: `create-video@4.0.539` ternyata menginstal Remotion **4.0.546** (terbaru), bukan 4.0.539. Git init gagal (exit 128, identitas git) tapi proyek tetap dibuat — tidak kritis.
- **✅ Render video contoh BERHASIL — 2× (24 Nov 2026):** komposisi `TestSkill` (720×720, 90 frame = 3 dtk, 30 fps; 1 scene: lingkaran merah spring-in + judul "Remotion Skills" fade/slide + subjudul, ditulis mengikuti `remotion-create` + `remotion-markup` + `compositions.md` + `video-layout.md`) di-render jadi `test-project/out/test-skill.mp4` (h264, 720×720, 30 fps, tepat 3,000 dtk, 43.490 byte) — 90/90 frame, ~26 dtk, exit 0. **Render ulang dengan CLI Motionite 4.0.539 juga BERHASIL** (`test-skill-4539.mp4`, spesifikasi identik) — selisih 7 patch versi TIDAK menimbulkan masalah. Frame dicek visual: t=2 dtk lingkaran + judul + subjudul tampil bersih; t=0,3 dtk lingkaran masih membesar (animasi benar-benar berjalan per frame, bukan gambar statis). File bukti: `test-project/out/test-skill.mp4`, `test-skill-4539.mp4`, `check-frame-t2.png`, `check-frame-t03.png`.
- **Belum diuji:** buka Remotion Studio di browser (butuh browser, sesuai skill `remotion-studio`); render di proyek Motionite yang sudah ada (tidak diubah — skills add hanya diuji di proyek test).
