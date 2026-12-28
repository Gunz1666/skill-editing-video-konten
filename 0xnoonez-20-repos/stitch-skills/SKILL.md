# stitch-skills (Google Stitch Design Skills)

> Kumpulan agent skill + plugin untuk [Google Stitch](https://stitch.withgoogle.com) — mengubah prompt teks/gambar menjadi layar UI, lalu mengubah layar itu menjadi kode React/React Native, video walkthrough, sampai website multi-halaman.
> Sumber: https://github.com/google-labs-code/stitch-skills
> Versi terverifikasi di disk: **1.0.0** (ketiga `plugin.json`: `stitch-design`, `stitch-build`, `stitch-utilities`) — lisensi Apache 2.0 (`LICENSE`)
> Standar: mengikuti [Agent Skills](https://agentskills.io) open standard; kompatibel dengan Codex, Antigravity, Gemini CLI, Claude Code, Cursor, dan OpenCode (instal manual).

## Apa fungsinya

Repo ini berisi **3 plugin dengan total 16 skill** di bawah `plugins/`. Tiap skill mengikuti struktur standar Agent Skills: `SKILL.md` (mission control), `scripts/`, `resources/`, `examples/`.

### Plugin `stitch-design` — alur kerja desain inti

| Skill | Fungsi | Contoh prompt |
|---|---|---|
| `stitch::code-to-design` | Ubah kode frontend (React, Vue, dll.) menjadi Stitch Design via ekstraksi HTML + design system + upload | "Upload kode frontend di `/path/to/dashboard` ke proyek Stitch 'Dashboard-Migration-2026'." |
| `stitch::generate-design` | Buat layar baru dari teks/gambar, edit layar yang ada, buat varian desain | "Buatkan tab browse untuk aplikasi mobile ide kencan." / "Buat 3 varian home screen dengan dark mode." |
| `stitch::manage-design-system` | Kelola design system di Stitch — upload DESIGN.md dan terapkan tema ke layar | "Upload design system dari `.stitch/DESIGN.md` dan terapkan ke semua layar." |
| `stitch::extract-design-md` | Ekstrak DESIGN.md yang komprehensif langsung dari source code frontend | "Scan `/src` dan ekstrak design system ke `.stitch/DESIGN.md`." |
| `stitch::extract-static-html` | Ekstrak HTML statis mandiri dari web app yang sedang jalan (CSS + gambar di-inline) | "Ekstrak snapshot HTML statis dari `http://localhost:3000/profile`." |
| `stitch::upload-to-stitch` | Upload aset lokal (gambar, mockup, HTML) ke proyek Stitch | "Upload `.stitch/landing_page.html` ke proyek Stitch `projects/987654321`." |

### Plugin `stitch-build` — dari desain menjadi kode

| Skill | Fungsi | Contoh prompt |
|---|---|---|
| `stitch::react-components` | Ubah layar Stitch menjadi sistem komponen React dengan validasi otomatis + konsistensi design token | "Convert semua layar di proyek Stitch `projects/123` menjadi komponen React." |
| `stitch::react-native` | Ubah desain HTML Stitch menjadi komponen React Native siap produksi (StyleSheet + kode per platform) | "Convert desain Stitch ke komponen React Native dengan tema dan navigasi." |
| `remotion` | Buat video walkthrough dari proyek Stitch pakai Remotion (transisi halus + zoom) | "Buatkan video walkthrough proyek Stitch `projects/456`." |
| `shadcn-ui` | Panduan expert integrasi dan membangun aplikasi dengan komponen shadcn/ui | "Set up shadcn/ui dan buatkan data table dengan sorting dan filtering." |
| `react-vite-dashboard` | Ubah layar Stitch menjadi dashboard React + Vite (TanStack Query, token DESIGN.md, pola baca Web3) | "Bangun dashboard portfolio DeFi dari layar Stitch ini memakai DESIGN.md kami." |

### Plugin `stitch-utilities` — utilitas dan penegak standar

| Skill | Fungsi | Contoh prompt |
|---|---|---|
| `design-md` | Analisis proyek Stitch dan hasilkan file DESIGN.md yang komprehensif | "Analisis proyek Stitch `projects/123` dan buatkan DESIGN.md." |
| `enhance-prompt` | Ubah ide UI yang samar menjadi prompt yang dipoles dan dioptimasi untuk Stitch | "Enhance prompt ini: 'make a settings page'." |
| `site-md` | Analisis brief proyek dan sintesis "konstitusi proyek" (SITE.md) untuk Stitch Build Loop | "Analisis brief proyek ini dan buatkan SITE.md untuk Stitch Build Loop." |
| `stitch-loop` | Hasilkan website multi-halaman lengkap dari satu prompt, dengan validasi otomatis | "Bangun website portfolio 5 halaman dengan Stitch." |
| `taste-design` | Hasilkan DESIGN.md yang menegakkan standar UI premium anti-generik | "Buatkan DESIGN.md premium dengan tipografi ketat dan warna terkalibrasi." |

## Kapan dipakai

- Saat pengguna mau **membuat layar UI dari prompt** ("buatkan layar login aplikasi X") tanpa menulis kode dulu — `generate-design` / `stitch-loop`.
- Saat ada desain/kode yang sudah ada dan mau **dipindah ke Stitch** atau sebaliknya **diubah jadi kode React/React Native** — `code-to-design` / `react-components` / `react-native`.
- Saat butuh **video walkthrough** dari sebuah desain (berguna untuk konten!) — skill `remotion` di plugin ini nyambung langsung ke Remotion, yang sudah dipakai pengguna lewat Motionite.
- Saat butuh **DESIGN.md** dari proyek yang sudah ada — `extract-design-md` / `design-md` (pasangan langsung skill `design.md` di folder sebelah).
- **Bukan** untuk desain yang tidak lewat Stitch — kalau tidak pakai Stitch, pakai `frontend-design` / `ui-ux-pro-max-skill` saja.

## Cara pakai minimal

### Prasyarat (wajib)

Skill-skill ini butuh **server Stitch MCP** yang sudah dikonfigurasi dan berjalan di lingkungan agen. Ikuti [Stitch MCP Setup](https://stitch.withgoogle.com/docs/mcp/setup/) untuk mendaftarkan server dan menyiapkan environment variable + kredensial. Tanpa itu, skill tidak bisa memanggil Stitch.

### Instalasi plugin (direkomendasikan — instal global penuh)

**Codex (via CLI):**

```bash
codex plugin marketplace add google-labs-code/stitch-skills --ref main \
  --sparse .agents/plugins \
  --sparse plugins/stitch-design \
  --sparse plugins/stitch-build \
  --sparse plugins/stitch-utilities
```

Lalu instal plugin yang dibutuhkan: `stitch-design`, `stitch-build`, `stitch-utilities`.

**Claude Code (ke proyek saat ini):**

```bash
npx plugins add google-labs-code/stitch-skills --scope project --target claude-code
```

**Cursor (ke workspace saat ini):**

```bash
npx plugins add google-labs-code/stitch-skills --scope workspace --target cursor
```

**OpenCode (manual):** copy folder skill yang dibutuhkan ke `.opencode/skills/` (atau `.claude/skills/` / `.agents/skills/`), lalu tambahkan entri MCP remote `stitch` di `opencode.json` dengan URL dari setup MCP Stitch. Perhatian: nama skill `stitch::…` harus diubah ke kebab-case lowercase yang sama dengan nama folder sebelum OpenCode mau memuatnya.

### Instal skill tertentu saja

```bash
npx skills add google-labs-code/stitch-skills
```

Perhatian upstream: skill-skill ini sering punya **inter-dependensi** — kalau instal selektif, pastikan semua dependensi ikut terinstal.

### Pakai lewat chat (setelah plugin + MCP aktif)

```
Buatkan layar browse untuk aplikasi mobile ide kencan. (generate-design)
Buatkan video walkthrough proyek Stitch projects/456. (remotion)
Bangun dashboard portfolio DeFi dari layar Stitch ini memakai DESIGN.md kami. (react-vite-dashboard)
```

## Catatan pribadi buat pengguna

- **Ini jembatan "prompt → layar → kode → video" yang paling lengkap di kelompok ini.** Alurnya nyambung dengan yang sudah pengguna pakai: Stitch untuk layar, lalu Remotion (sudah ada via Motionite) untuk video walkthrough — cocok untuk konten demo.
- **Batasan terbesar: butuh akun + setup Stitch MCP.** Skill-skill ini tidak berguna tanpa server MCP Stitch yang terkonfigurasi (butuh kredensial dari akun Google/Stitch pengguna). Itu langkah yang hanya pengguna yang bisa lakukan — jangan minta tokennya dibuatkan tanpa persetujuan.
- Skill `react-vite-dashboard` menyebut pola baca **Web3** — relevan dengan dunia pengguna (Rialo, Portaldot).
- Perhatian OpenCode: kalau pengguna pakai OpenCode, nama skill `stitch::…` harus di-rename dulu ke kebab-case.
- Repo ini menyatakan: **bukan produk resmi Google** dan tidak eligible untuk Google Open Source Software Vulnerability Rewards Program.
- Status di VM ini: **DOKUMENTASI SAJA** — clone `--depth 1` (692K), `.git` dihapus, README + `SKILL.md` contoh (`generate-design`) + `plugin.json` dibaca, SKILL.md ini ditulis. Tidak ada install/build/test yang dijalankan, dan Stitch MCP belum disiapkan (butuh akun pengguna).
