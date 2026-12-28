# anidoodle — Skill (catatan lokal Bahasa Indonesia)

> Skill upstream (Bahasa Inggris, lengkap): `skills/anidoodle/SKILL.md`
> File ini adalah ringkasan lokal + catatan instalasi dan verifikasi di VM karakter.
> Repo asli: https://github.com/alexgreensh/anidoodle — lisensi Apache 2.0.
> Penulis: Alex Greenshpun (10x Company).

## Apa itu anidoodle

Anidoodle adalah skill + engine untuk membuat ilustrasi, film gambar-tangan
(hand-drawn), dan animasi **sepenuhnya dari kode** — bukan dari model gambar.
Satu fungsi murni menggambar setiap frame; fungsi lain mengarang musiknya.
Hasilnya deterministik: sumber yang sama selalu menghasilkan piksel dan suara
yang sama persis, di mesin apa pun, ukuran apa pun.

Yang bisa dibuat: still (hero, poster, kartu, spot art), film timelapse
"gambar yang menggambar dirinya sendiri", loop/stiker/logo animasi, film cerita
panjang berapa pun, film 3D (three.js), explainer/infografik, launch film
produk, pelajaran menggambar, karakter yang konsisten di semua gaya, dan
ilustrasi web interaktif.

**"Pay once, draw forever" hanya slogan** — maksudnya kode ditulis sekali,
render berkali-kali gratis. Bukan pembayaran. Jangan bayar apa pun.

## 32 gaya doodle / gambar tangan

Daftar lengkap + resep tiap gaya: `skills/anidoodle/references/styles/INDEX.md`
(dihasilkan dari `engine/src/canvas-core/`).

| # | Gaya | Modul |
|---|---|---|
| 1 | Crayon | `balloon` |
| 2 | Cyanotype blueprint | `blueprint` |
| 3 | Broken colour | `brokenColour` |
| 4 | Charcoal erasure | `charcoalErasure` |
| 5 | Coloured pencil | `colouredPencil` |
| 6 | Dream glaze | `dreamGlaze` |
| 7 | Hand embroidery | `embroidery` |
| 8 | Flat vector | `flatVector` |
| 9 | Folk-tale storybook | `folkTale` |
| 10 | Cut-paper collage | `fox` |
| 11 | Newsprint halftone | `halftone` |
| 12 | Isometric cutaway | `isometric` |
| 13 | Marker comic | `koi` |
| 14 | Risograph | `lighthouse` |
| 15 | Low-poly 3D | `lowPoly` |
| 16 | Single-line engraving | `mellan` |
| 17 | Mid-century gouache | `midCentury` |
| 18 | Chalkboard | `moonPhases` |
| 19 | Painted oil | `paintedOil` |
| 20 | Toy-theatre paper collage | `paperCraft` |
| 21 | Pixel art | `pixelArt` |
| 22 | Ballpoint sketch | `pocketWatch` |
| 23 | Pencil & watercolour | `ranunculus` |
| 24 | Rubber hose | `rubberHose` |
| 25 | Archival scrapbook | `scrapbook` |
| 26 | Scratchboard | `scratchboard` |
| 27 | Pen-and-ink stipple | `stipple` |
| 28 | Storybook pencil + watercolour | `storybook` |
| 29 | Sumi-e | `sumiE` |
| 30 | Toy brick | `toyBrick` |
| 31 | Ukiyo-e woodblock | `woodcut` |
| 32 | Ink & line-wash | `wren` |

Setiap gaya punya modul "draw-film" (mis. `balloonDraw`, `foxDraw`,
`koiDraw`) yang merender film gambar itu dibuat selangkah demi selangkah.
Total film yang dikenali engine: 108 (lihat `node tools/render.mjs --help`).

Musik: 21 genre/vokabuler, skor dikarang dari data (bukan rekaman).
Sound pack opsional 373 MB (8 instrumen akustik rekaman nyata) **TIDAK
diunduh** — sesuai perintah pengguna; tanpa pack pun semua skor tetap jalan.
Pengunduhnya (`engine/tools/soundfetch.mjs`) memverifikasi hash; tetap wajib
minta izin pengguna dulu sebelum mengunduh.

## Cara install (sudah terbukti di VM karakter, 10 Des 2026)

Cara resmi ada tiga; yang dipakai di VM ini adalah **salin folder skill**,
karena harness ini bukan Claude Code / Codex / Grok Build:

1. Repo sudah ter-clone di:
   `~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-10/anidoodle/`
   Skill aktif: `skills/anidoodle/` (berisi `SKILL.md`, `engine/`,
   `references/`, `styles/`, `example/`). Salinan plugin yang sama ada di
   `plugins/anidoodle/skills/anidoodle/`.
2. Install dependensi engine (Node 20+, sudah Node 24.22.1 di VM):
   ```bash
   cd skills/anidoodle/engine
   npm install --no-audit --no-fund   # 187 paket: esbuild, three, playwright-core, typescript
   ```
3. Browser: Playwright Chromium sudah ada di `~/.cache/ms-playwright/`
   (`chromium-1255` + `chromium_headless_shell-1255`) — **jangan unduh ulang**.
   ffmpeg 8.1.2 sudah tersedia untuk encode video.
4. Cara resmi lain (tidak dipakai di VM ini, hanya referensi):
   - Claude Code: `/plugin marketplace add alexgreensh/anidoodle` lalu
     `/plugin install anidoodle@alexgreensh-anidoodle`
   - Codex: `codex plugin marketplace add alexgreensh/anidoodle`
   - Grok Build: `grok plugin marketplace add alexgreensh/anidoodle` +
     `grok plugin install anidoodle --trust`

## Cara pakai singkat (render satu doodle contoh)

Jalankan dari `skills/anidoodle/engine/`:

```bash
# 1. Satu still — balon udara gaya crayon, 540x540 (scale 0.5)
node tools/still.mjs balloon --frame 0 --out out/balloon.png --scale 0.5

# 2. Klip pendek — balon yang menggambar dirinya sendiri, 2 detik, 270x270
node tools/render.mjs balloonDraw --from 0 --to 60 --scale 0.25 --out out/balloon-2s.gif
node tools/render.mjs balloonDraw --from 0 --to 60 --scale 0.25 --out out/balloon-2s.mp4

# 3. Proyek baru (scaffold) — lihat catatan di bawah
node tools/scaffold.mjs ~/art --still hero --film intro --format 1x1 --duration 5
cd ~/art && npm install
node tools/still.mjs hero --out out/hero.png --scale 2
node tools/render.mjs intro --out out/intro.mp4
node tools/gate.mjs intro            # cek determinisme + kontrak
node tools/verify-export.mjs intro --file out/intro.mp4
```

Perintah lain yang berguna: `tools/emit.mjs` (satu file HTML offline),
`tools/music.mjs check` (cek skor sebelum didengar), `tools/launch.mjs new|ship`
(film launch produk).

Aturan kerja dari skill upstream (ringkas): baca
`references/workflows/start-here.md` dulu — tanya satu per satu hanya yang
belum jelas (apa yang dibuat, gaya apa, bentuk/ukuran, durasi, suara,
karakter). Buktikan tampilan di SATU still dulu, baru bangun sampai selesai.
Musik: tanya pengguna dulu sebelum mengerjakan skor; jangan unduh sound pack
tanpa izin.

## Status final — TERINSTAL + TERVERIFIKASI (10 Des 2026)

- `npm install` di `skills/anidoodle/engine`: **berhasil**, 187 paket.
- Render still `balloon` frame 0: **berhasil**, reproducible (md5 sama di
  dua kali gambar), 814.781 byte, PNG 540x540.
- Render klip `balloonDraw` frame 0–60: **berhasil** — GIF 23.874 byte dan
  MP4 (h264) 12.745 byte, 270x270, 30 fps, 60 frame, durasi 2,000 detik;
  cek determinisme engine: 1/1 probe frame hash-identik.
- Gambar still dicek visual: balon udara warna-warni gaya crayon, langit
  biru bergaris, matahari, awan, bukit hijau — sesuai gaya crayon.
- Bukti render: folder `verification/` di repo ini
  (`balloon-frame0.png`, `balloon-draw-2s.gif`, `balloon-draw-2s.mp4`).
- Sound pack 373 MB: **tidak diunduh** (opsional, sesuai perintah).

### Catatan

- Proyek contoh hasil `scaffold.mjs` dibuat di `~/workspace/anidoodle-test/`,
  tetapi isinya (salinan tools engine) sempat ditandai runtime
  execution-risk check — jadi `npm install` / render **di dalam folder
  scaffold itu tidak dijalankan**. Verifikasi render dilakukan langsung
  lewat engine di repo (kode yang sama, sudah lolos security check saat
  riset). Kalau pengguna mau pakai proyek scaffold itu, perlu konfirmasi
  eksplisit darinya untuk menjalankan kode di folder tersebut.
- Contoh film lengkap "Mechanical Lepidoptera" (47 detik, 1.410 frame)
  ada di `skills/anidoodle/example/` — untuk dipelajari, bukan disalin.
