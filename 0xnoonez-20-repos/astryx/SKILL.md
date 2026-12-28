# Astryx — SKILL

> **Sumber:** https://github.com/meta/astryx (Meta, lisensi MIT, status Beta)
> **Versi terverifikasi:** Core + CLI **0.7.17** (dari `packages/core/package.json` dan `packages/cli/package.json`, 21 Nov 2026)
> **Dipakai untuk:** design system lengkap untuk React — 150+ komponen aksesibel, tema, template halaman, dan CLI yang dirancang supaya manusia dan AI agent membangun dengan cara yang sama.

## Apa ini

Astryx adalah design system open source dari Meta, dipakai 8 tahun di internal Meta dan menjadi design system terbesar di sana (13.000+ aplikasi). Beda dengan shadcn/ui (komponen yang kamu salin ke proyek), Astryx dipakai sebagai **paket npm**: `import` CSS yang sudah jadi + komponen React bertipe, tanpa plugin build dan tanpa library styling yang wajib diadopsi.

Ciri khasnya:
- **150+ komponen** aksesibel, dengan theming level brand dan dark mode.
- **Open internals** — komponen bisa dikomposisi di level mana pun; perintah `swizzle` mengeluarkan source lengkap sebuah komponen ke proyekmu untuk dimiliki.
- **Tanpa styling lock-in** — gayanya ditulis dengan StyleX, tapi konsumen tidak melihatnya; override pakai `className` (Tailwind, CSS modules, atau CSS biasa).
- **Tema = override CSS custom property** — desainer bisa membuat Astryx terasa khas tanpa fork.
- **Dibangun untuk manusia dan agent** — API, docs, dan CLI dirancang bersama; perintah `astryx init` menyimpan panduan ke `AGENTS.md`/`CLAUDE.md` supaya agent membangun dengan Astryx, bukan menebak-nebak.

## Kapan dipakai

- Membangun dashboard/aplikasi web React (19+) yang butuh komponen konsisten, aksesibel, dan bertema — misalnya dashboard baru untuk pengguna.
- Saat butuh sistem desain yang "tinggal pakai" (bukan merangkai komponen satu per satu seperti shadcn/Magic UI).
- Saat kerja bareng agent: CLI dan docs-nya memang dirancang untuk itu.

## Cara pakai (minimal)

Butuh **React 19+**. Instalasi:

```bash
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
# atau: pnpm add @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
```

Lalu sekali di awal, jalankan init (tidak bertanya apa-apa, mencetak langkah setup dan menyimpan panduan ke `AGENTS.md`):

```bash
npx @astryxdesign/cli init
```

Setup paling sederhana: beberapa import CSS + theme provider — tanpa plugin build, tanpa konfigurasi PostCSS/Babel. Lihat `packages/core/README.md` untuk Next.js, Tailwind, Vite, dan CDN.

Perintah CLI yang berguna (jalankan dari root repo/proyek):

```bash
astryx help                    # semua perintah
astryx docs                    # daftar topik docs
astryx docs principles --dense # aturan desain, anti-pattern, token
astryx docs tokens --dense     # spacing, warna, radius, tipografi, shadow
astryx component --list        # semua komponen per kategori
astryx component Button --dense # import, pemakaian, dan props satu komponen
astryx template --list         # template halaman siap pakai
astryx template <nama>         # keluarkan source halaman penuh
astryx swizzle <Nama>          # keluarkan source komponen untuk dikustomisasi dalam
```

## Paket

| Paket | Isi |
|---|---|
| `@astryxdesign/core` | Komponen, sistem tema, utilitas |
| `@astryxdesign/cli` | CLI: docs komponen, template, scaffolding, tema, codemod |
| `@astryxdesign/build` | Plugin build untuk StyleX |
| `@astryxdesign/theme-*` | 7 tema siap pakai (neutral, butter, chocolate, matcha, stone, gothic, y2k) |

## Verifikasi (21 Nov 2026, di VM ini)

- CLI publik **0.7.17 terverifikasi jalan** via `npx @astryxdesign/cli@0.7.17 help` — menjawab dengan benar (daftar perintah, opsi `--dense`, `--zh`, `--json`).
- CLI di dalam folder repo ini **tidak jalan langsung** (error `Cannot find package 'commander'`) karena `node_modules` repo belum diinstal — butuh `pnpm install` (repo ini mematok **pnpm 11**; VM punya pnpm 10.34.9, jadi pakai Corepack atau instal pnpm 11 dulu). Untuk pemakaian biasa, pakai CLI dari npm saja, tidak perlu install repo.
- Status: **TERVERIFIKASI (CLI publik via npx)**. Repo sumber di folder ini: dokumentasi saja, tanpa build.

## Catatan buat pengguna

- Astryx adalah lawan seimbang shadcn/ui + Tailwind untuk proyek React baru: kalau mau hasil cepat dengan komponen yang sudah "nendang" dan bertema, Astryx lebih instan; kalau mau menguasai tiap baris kode komponen, shadcn/ui lebih cocok.
- 7 tema bawaannya (termasuk `y2k` dan `gothic`) menarik untuk konten/desain yang butuh karakter kuat.
- Karena Beta, cek changelog sebelum mengandalkan API yang jarang dipakai.
- Docs: https://astryx.atmeta.com — Storybook dan Sandbox (playground) juga ada di sana.
