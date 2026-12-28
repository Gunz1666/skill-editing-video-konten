# UI/UX Pro Max

> Skill desain UI/UX berbasis AI: mesin penalaran yang menghasilkan design system lengkap (pola landing page, gaya visual, palet warna, tipografi, anti-pattern, checklist pra-rilis) dari satu deskripsi produk.
> Sumber: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
> Versi terverifikasi di disk: **2.15.0** (skill.json) — lisensi MIT, oleh NextLevelBuilder (https://uupm.cc)

## Apa fungsinya

UI/UX Pro Max adalah skill untuk agen AI (Claude Code, Cursor, Windsurf, Codex CLI, Gemini CLI, dll.) yang memberi "kecerdasan desain" saat membangun antarmuka. Isi katalognya:

- **80 gaya UI** yang bisa dicari (51 aktif): Glassmorphism, Claymorphism, Minimalism, Brutalism, Neumorphism, Bento Grid, Dark Mode, AI-Native UI, dll.
- **194 aturan penalaran per industri** (v2.0): tiap jenis produk (SaaS, fintech, klinik, spa, e-commerce, Web3/NFT, dll.) punya pola, gaya, warna, tipografi, efek, dan anti-pattern sendiri.
- **194 palet warna** (1:1 dengan 194 jenis produk), **74 pasangan font** (Google Fonts), **25 jenis chart** untuk dashboard, **141 panduan UX** (aksesibilitas, form error, teks responsif, peta, dll.).
- **22 tech stack**: React, Next.js, Vue, Nuxt, Svelte, Astro, HTML+Tailwind, shadcn/ui, SwiftUI, React Native, Flutter, Jetpack Compose, Laravel, Three.js, dll.
- **Design System Generator**: dari satu prompt ("landing page untuk spa kecantikan") menghasilkan pola + gaya + warna + tipografi + efek + yang harus dihindari + checklist pra-rilis. Bisa diekspor jadi token W3C Design Tokens (JSON) atau CSS variables, dan disimpan sebagai `MASTER.md` + override per halaman.
- Pencarian memakai mesin BM25 (script Python, stdlib saja, tanpa network). Mendukung filter RTL (`--rtl=full/partial`) untuk antarmuka Arab/Ibrani/Persia.

Ada juga versi **Premium** (berbayar, di uupm.cc): brand identity, desain logo, CIP, banner, slide presentasi, ikonografi, dan integrasi AI image generation. Repo ini adalah versi Basic (open source, gratis).

## Kapan dipakai

- Saat pengguna minta dibuatkan landing page, dashboard, portfolio, atau aplikasi mobile/web apa pun — skill ini yang menentukan "rasa" desainnya supaya tidak generik.
- Saat me-retheme aplikasi yang sudah ada ke gaya tertentu (mis. "Minimalism & Swiss Style").
- Saat butuh palet warna + font yang cocok untuk industri tertentu, atau checklist aksesibilitas sebelum rilis.
- Pasangan alami dengan **OpenDesign** (bangun UI-nya) dan **Motionite** (animasi/video motion dari desain itu).

## Cara pakai minimal

### Instalasi (sekali, oleh manusia — agen tidak boleh instal software sendiri)

```bash
# Cara CLI (direkomendasikan)
npm install -g ui-ux-pro-max-cli
cd /path/to/project
uipro init --ai claude      # atau: cursor, windsurf, codex, gemini, opencode, all
uipro init --ai claude --global   # instal global ke ~/.claude/skills/

# Tanpa instal global:
npx ui-ux-pro-max-cli init --ai claude

# Atau via Claude Marketplace:
# /plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
# /plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

Syarat: Python 3.x (untuk script pencarian, stdlib saja).

### Pakai lewat chat (skill aktif otomatis)

```
Build a landing page for my SaaS product
Create a dashboard for healthcare analytics
Design a portfolio website with dark mode
```

Untuk Kiro / Roo Code / KiloCode pakai slash command: `/ui-ux-pro-max Build a landing page for my SaaS product`

### Perintah lanjutan — generator design system langsung

```bash
# Hasilkan design system lengkap (ASCII)
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "beauty spa wellness" --design-system -p "Serenity Spa"

# Output Markdown, atau ekspor token
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "fintech banking" --design-system -f markdown
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "fintech dashboard" --design-system --tokens dtcg
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "fintech dashboard" --design-system --tokens css

# Simpan permanen (MASTER.md + preview + token) untuk dipakai lintas sesi
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "SaaS dashboard" --design-system --persist -p "MyApp"
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "SaaS dashboard" --design-system --persist --preview -p "MyApp"

# Pencarian per domain
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "glassmorphism" --domain style
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "elegant serif" --domain typography
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "dashboard" --domain chart
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "error summary validation" --domain ux
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "form validation" --stack react
```

Struktur hasil `--persist` (pola Master + Overrides):

```
design-system/
└── myapp/
    ├── MASTER.md        # sumber kebenaran global
    ├── preview.html     # pratinjau statis palet & komponen
    ├── tokens.json      # W3C Design Tokens
    ├── tokens.css       # CSS variables
    └── pages/
        └── dashboard.md # override khusus halaman (menang atas Master)
```

### Re-theme aplikasi yang sudah ada

```
Use the ui-ux-pro-max skill to retheme my existing React app.
Target style: Minimalism & Swiss Style.
First inspect the framework and styling-library versions, routes, components,
styles, and existing theme tokens. Keep the current component structure,
behavior, and business logic. Reuse and update the existing semantic tokens;
add missing tokens rather than creating a parallel theme system.
Verify contrast, keyboard focus, responsive layouts, and all supported light/dark modes.
Summarize changed files and any remaining hard-coded styles.
```

## Catatan pribadi buat pengguna

- **Ini skill desain paling "siap pakai" di kelompok ini**: katalognya data (CSV + script Python), bukan model — jadi tidak butuh API key apa pun untuk dipakai. Cocok untuk dashboard (mis. dashboard skill karakter), landing page Rialo, atau cover konten.
- **Alur kerja yang disarankan**: UI/UX Pro Max untuk menentukan design system (warna, font, pola) → OpenDesign untuk membangun UI-nya → Motionite untuk motion/video. Tiga skill ini saling melengkapi, bukan saling menggantikan.
- **Jangan upload ZIP repo ini ke Claude.ai**: isinya >200 file, akan ditolak. Pakai CLI (`uipro init`) atau Marketplace.
- **Anti-pattern favoritnya**: "AI purple/pink gradients" — skill ini secara eksplisit melarang gradien ungu/pink khas AI untuk banyak industri (mis. banking). Berguna supaya hasil desain tidak terlihat generik.
- **Perhatian**: repo ini juga berisi CLI installer dan aset dev (folder `cli/`, `src/`, `preview/`, `gallery/`). Yang dipakai agen sehari-hari hanya data + script di bawah `src/ui-ux-pro-max/` setelah diinstal via `uipro init`.
- Status di VM ini: **DOKUMENTASI SAJA** — clone `--depth 1` (24M), `.git` dihapus, README + skill.json dibaca, SKILL.md ini ditulis. Tidak ada build/instalasi yang dijalankan.
