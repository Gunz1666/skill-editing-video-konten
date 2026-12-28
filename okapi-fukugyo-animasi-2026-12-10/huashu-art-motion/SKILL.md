# huashu-art-motion

## Apa itu

**huashu-art-motion** adalah skill animasi seni: coding agent menulis gaya seni menjadi
lukisan yang bergerak — semuanya digambar dengan kode (Canvas/SVG), bukan gambar AI.
Dibuat oleh 花叔 Huashu ([@AlchainHust](https://x.com/AlchainHust)).

- **36 gaya seni** dengan implementasi nyata + 17 kartu resep riset (total 53 kartu resep
  di `repo/references/风格配方/`): Van Gogh, Monet, Bauhaus, mural Mesir, 8-bit, dll.
- **9 kartu grammar explainer** (tata bahasa video penjelasan ala Kurzgesagt, Vox,
  3Blue1Brown, whiteboard, storytime, teks kinetik, keynote UI, grafik keuangan,
  presenter) — 8 di antaranya punya film contoh + klip berparameter + contoh spec.
- **17 library** di `repo/scripts/engine/lib/` (kuas, renderer, post-effect, rangka,
  kamera, grafik, tipografi, dll).
- Pipeline lengkap: `render.py` (render) → `qa.py` (pemeriksaan numerik) →
  `film_gate.py` (gerbang anti-PPT) → `deliver.py` (penyerahan satu perintah).
- Musik juga disintesis murni dengan kode (grid BPM, pergantian instrumen per motif).

## Sumber & lisensi

- Repo: https://github.com/alchaincyf/huashu-art-motion
- Lisensi: **MIT** (kode dan dokumen). Pengecualian: data turunan goresan
  `reference_films/spacex/.../strokes.js` tetap Arphic Public License; font di
  `scripts/engine/lib/fonts/` mengikuti lisensi OFL masing-masing; citra kartun dan
  frame karakter Huashu serta Clawd hanya untuk demonstrasi, tidak dilisensikan MIT.
- Versi skill di repo: 1.3.1. Commit yang di-clone: `d67c6abf5228f6f589a9a72b56d6ca3de952ed4f`
  (10 Des 2026). Clone: `git clone --depth 1` tanggal 10 Des 2026.

## Instalasi (yang dipakai di VM ini)

VM: Ubuntu, Node v24.22.1, Python 3.12.3, ffmpeg 8.1.2, RAM ~7 GB, tanpa GPU,
tanpa display. Prasyarat: `uv` + ffmpeg + Playwright Chromium.

1. Clone repo ke folder skill ini:
   ```sh
   git clone --depth 1 https://github.com/alchaincyf/huashu-art-motion repo
   ```
2. `uv` ternyata **sudah terpasang** di VM (`~/.local/bin/uv`, v0.13.13) — jadi
   `pip install uv` tidak jadi dipakai (pip sistem menolak karena PEP 668
   externally-managed). Kalau di VM lain `uv` belum ada, cara yang diutamakan:
   `pip install uv` (atau installer resmi Astral).
   Pastikan `~/.local/bin` ada di PATH:
   ```sh
   export PATH="$HOME/.local/bin:$PATH"
   ```
3. ffmpeg sudah ada (8.1.2).
4. Install Playwright Chromium (perintah dari README repo):
   ```sh
   cd repo
   uv run --with playwright playwright install chromium
   ```
   Mengunduh ~125,7 MiB (Chromium Headless Shell 159.0.8154.6, playwright
   chromium-headless-shell v1255) ke `~/.cache/ms-playwright/`. Catatan: percobaan
   pertama sempat terputus karena service restart; percobaan kedua berhasil
   (selesai ~6,5 menit).

## Cara pakai

Panduan utama: `repo/README.id.md` (versi Bahasa Indonesia). Dokumen referensi
lainnya mayoritas berbahasa Mandarin — lihat batasan di bawah.

```sh
cd repo
# Satu frame segmen Van Gogh (contoh dari README)
uv run --with playwright python scripts/engine/render.py --solo 09_postimp --stills 0.3 --out 试渲

# Satu segmen gaya seni jadi video (durasi 0–3 detik, 960x540, 24 fps)
uv run --with playwright python scripts/engine/render.py \
  --solo 09_postimp --from 0 --to 3 --fps 24 --width 960 --height 540 \
  --no-counter --out /tmp/huashu-test/vangogh-3s.mp4

# Klip explainer berparameter dari contoh spec (mis. grafik keuangan)
uv run --with playwright python scripts/engine/render.py \
  --spec scripts/engine/examples/t3_finance_chart.json --out 财经图表.mp4

# Pemeriksaan kualitas + gerbang penyerahan
uv run scripts/qa.py --project <工程>
uv run scripts/deliver.py 成片.mp4 --root <项目> --qa <qa> --out output/
```

Alur kerja lengkap (baca `repo/SKILL.md` di root repo, berbahasa Mandarin):
tulis shot list → lint storyboard → render per adegan → gabung dengan ffmpeg →
QA → deliver. Satu gaya = satu set warna; jangan campur gaya per adegan.
Semua random memakai seed (deterministik: render dua kali di waktu yang sama
hasilnya identik piksel-per-piksel).

## Daftar gaya yang tersedia

Kartu resep di `repo/references/风格配方/` (53 kartu, ID 01–55; nomor 07 tidak ada):

| ID | Gaya | ID | Gaya |
|---|---|---|---|
| 01 | Gua prasejarah (cave) | 28 | Monet |
| 02 | Mesir Kuno | 29 | Seurat |
| 03 | Yunani | 30 | Matisse |
| 04 | Romawi | 31 | Haring |
| 05 | Gotik | 32 | Rembrandt |
| 06 | Renaisans | 33 | Rubber hose |
| 08 | Impresionisme | 34 | Wayang kulit (shadow puppet) |
| 09 | Post-Impresionisme (Van Gogh) | 35 | Shinkai |
| 10 | Art Nouveau | 36 | Picasso Blue |
| 11 | Kubisme | 37 | Rick & Morty (SVG mandiri) |
| 12 | Bauhaus | 38–44 | Giotto, Piero, Raphael, Michelangelo, Guardi, Lorenzetti, Cortona |
| 13 | Pop Art | 45–48 | Renoir, Pissarro, Sisley, Gauguin |
| 14 | 8-bit | 49 | Chagall |
| 15 | Raytrace | 50 | Ma Yuan |
| 16 | 2026 | 51 | Miniatur Persia |
| 17 | Tinta (ink) | 52 | South Park |
| 18 | Klimt | 53 | Pixar |
| 19 | Munch | 55 | Dunhuang |
| 20 | Dunhuang | | |
| 21 | Kusama | | |
| 22 | Konstruktivisme | | |
| 23 | Dalí | | |
| 24 | Hopper | | |
| 25 | Ghibli | | |
| 26 | Vaporwave | | |
| 27 | Kirby | | |

ID 01–37 adalah gaya dengan implementasi nyata; ID 38–55 adalah resep riset
(baru divalidasi gambarnya, belum tentu setara kualitas implementasi).
Total file scene di `repo/scripts/engine/scenes/`: 54 file `.js`.

9 grammar explainer (di `repo/references/动画语法/` + contoh spec di
`repo/scripts/engine/examples/`): y1 Kurzgesagt, y2 Vox, y3 whiteboard,
t1 3Blue1Brown, y4 storytime, y5 kinetic type, t2 keynote UI,
t3 finance chart, y6 presenter explainer.

## Status verifikasi

**TERVERIFIKASI — 10 Des 2026, VM karakter.**

Test render nyata (scene non-manusia, tanpa image-gen eksternal):

```sh
uv run --with playwright python scripts/engine/render.py \
  --solo 09_postimp --from 0 --to 3 --fps 24 --width 960 --height 540 \
  --no-counter --out /tmp/huashu-test/vangogh-3s.mp4
```

- **Exit code: 0** — perintah selesai dengan `done -> /tmp/huashu-test/vangogh-3s.mp4`
- **File:** `verification/vangogh-3s.mp4` — 3.808.250 byte (~3,8 MB)
- **Durasi (ffprobe): 3,000 detik**, codec h264, 960×540, 24 fps
- **Isi terverifikasi visual:** frame detik 1,5 (`verification/frame-1.5s.png`)
  menunjukkan animasi gaya Van Gogh asli — sapuan impasto biru, pusaran langit
  Starry Night, bunga matahari. Bukan frame kosong/hitam.
- Prasyarat terverifikasi: `uv` 0.13.13, ffmpeg 8.1.2, Chromium Headless Shell
  159.0.8154.6 di `~/.cache/ms-playwright/`.

## Batasan

- **Dokumen dominan Mandarin.** README tersedia dalam Bahasa Indonesia
  (`repo/README.id.md`) — pakai itu sebagai panduan utama. `repo/SKILL.md` dan
  sebagian besar dokumen `repo/references/` berbahasa Mandarin.
- **Karakter orang butuh image-generation eksternal.** Repo ini TIDAK menyertakan
  model image-gen; tokoh manusia dibuat sebagai frame oleh model gambar eksternal,
  lalu dikomposit oleh kode repo. Jangan generate gambar orang untuk test tanpa
  izin/persetujuan pengguna.
- **VM tanpa GPU — render CPU.** Render 3 detik 960×540 memakan ~30 detik
  (72 frame @ 24 fps). Render 1920×1080 durasi panjang akan jauh lebih lambat;
  pakai resolusi lebih kecil dulu untuk test.
- Render memakai Chromium headless via Playwright; butuh koneksi internet saat
  pertama kali install Chromium.
- Repo ini tidak mengunduh binary/download aneh — script Python transparan
  (`scripts/engine/render.py`, `qa.py`, `deliver.py`, `film_gate.py`,
  `font_subset.py`). Sudah lolos security check saat riset 10 Des 2026.
- Jangan sentuh folder repo lain dan jangan install EffectCraft (aturan tugas).
