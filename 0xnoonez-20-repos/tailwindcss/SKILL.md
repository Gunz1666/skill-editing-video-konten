# Tailwind CSS

> Skill ini ditulis sendiri dari README repo tailwindlabs/tailwindcss
> (clone 2026-11-21, versi 4.3.5).
> Sumber: https://github.com/tailwindlabs/tailwindcss
> Lisensi: MIT. Bahasa: TypeScript + Rust (mesin inti). Dokumen:
> https://tailwindcss.com

## Apa fungsinya

Tailwind CSS adalah framework CSS utility-first: gaya ditulis sebagai
kelas-kelas kecil langsung di markup (`flex`, `pt-4`, `text-center`,
`bg-primary`), bukan sebagai stylesheet yang ditulis tangan per
komponen. Versi 4 (yang ada di repo ini) memakai mesin baru berbasis
Rust + Lightning CSS, konfigurasi lewat CSS (`@import "tailwindcss"`,
`@theme`), dan tidak lagi butuh `tailwind.config.js` untuk pemakaian
umum. Repo ini adalah monorepo sumbernya: paket `tailwindcss` (4.3.5),
CLI standalone (`@tailwindcss/cli`, 4.3.5), serta integrasi Vite,
PostCSS, webpack, dan Turbopack.

## Kapan dipakai

- Menata tampilan situs, dashboard, atau aplikasi web apa pun —
  hampir semua proyek UI pengguna (termasuk yang memakai shadcn/ui).
- Membuat tema dan design token sendiri lewat `@theme` di CSS
  (warna, font, spacing, breakpoint).
- Build CSS dari file HTML/JS/TS apa pun: CLI memindai sumber,
  hanya mengeluarkan utility yang benar-benar dipakai.
- Dipakai bersama shadcn/ui: shadcn menyediakan komponen,
  Tailwind menyediakan utility dan tema di baliknya.

## Cara pakai minimal

Pasang sebagai dependensi proyek (npm):

```bash
npm install tailwindcss @tailwindcss/cli
```

Buat file CSS utama, mis. `src/input.css`:

```css
@import "tailwindcss";
```

Lalu build dengan CLI (memindai file sumber dan menulis CSS hasil):

```bash
npx @tailwindcss/cli -i ./src/input.css -o ./dist/output.css
```

Untuk pengembangan, tambah `--watch` supaya CSS dibuat ulang tiap
ada perubahan:

```bash
npx @tailwindcss/cli -i ./src/input.css -o ./dist/output.css --watch
```

Contoh pemakaian di HTML — kelas utility langsung di markup:

```html
<div class="flex flex-col gap-4 rounded-xl bg-white p-6 shadow">
  <h1 class="text-xl font-bold text-zinc-900">Judul</h1>
  <p class="text-sm text-zinc-500">Isi paragraf.</p>
</div>
```

Kustomisasi tema lewat `@theme` di CSS yang sama (tanpa file
konfigurasi JS):

```css
@import "tailwindcss";

@theme {
  --color-brand: #a9ddd3;
  --font-display: "Inter", sans-serif;
}
```

Setelah itu kelas seperti `bg-brand` dan `font-display` langsung
bisa dipakai. Variasi lain: `@tailwindcss/vite` untuk proyek Vite,
`@tailwindcss/postcss` untuk PostCSS, `@tailwindcss/browser` untuk
build langsung di browser (tanpa langkah build).

## Aturan penting

- Jangan menulis CSS per komponen kalau sudah ada utility yang
  setara — itu inti utility-first.
- Warna dan tipografi sebaiknya lewat token tema (`@theme`) atau
  token semantik shadcn (`bg-background`, `text-muted-foreground`),
  bukan nilai mentah yang tersebar (`bg-blue-500`).
- Di Tailwind v4, `@tailwind base; @tailwind components; @tailwind
  utilities;` dan `tailwind.config.js` adalah cara lama (v3) —
  pakai `@import "tailwindcss"` dan `@theme`.
- CLI hanya mengeluarkan utility yang terdeteksi dari file sumber
  yang dipindai; kelas yang dibuat dinamis lewat string (mis.
  `"bg-" + warna`) tidak terdeteksi — tulis kelas lengkapnya.

## Catatan pribadi buat pengguna

- Ini fondasi styling untuk semua dashboard dan situs kontenmu,
  dan pasangan wajib shadcn/ui: shadcn mengatur komponen, Tailwind
  mengatur utility dan tema.
- Warna brand Rialo yang sudah kamu pakai (krem `#E8E3D5`, mint
  `#A9DDD3`, hitam `#010101`) paling rapi didaftarkan sebagai token
  `@theme` — mis. `--color-rialo-mint: #A9DDD3` — lalu dipakai
  sebagai `bg-rialo-mint` di mana-mana, konsisten di semua konten.
- Repo ini monorepo besar (Rust + banyak paket). `package.json` di
  root hanya placeholder privat (`@tailwindcss/root` 1.0.0); versi
  yang berlaku adalah paket `tailwindcss` 4.3.5
  (`packages/tailwindcss/package.json`). Pemakaian normal cukup
  `npm install tailwindcss @tailwindcss/cli` — jangan menjalankan
  build monorepo dari source kecuali memang mau mengembangkan
  Tailwind sendiri.

## Status verifikasi di VM ini (2026-11-21)

- Repo di-clone `--depth 1` dari GitHub dan `.git` dihapus.
- CLI terverifikasi lewat npm (bukan dari build source repo):
  `@tailwindcss/cli` 4.3.5, `--help` jalan, dan build cepat pada
  satu file contoh berhasil menghasilkan CSS (lihat laporan
  verifikasi; file bukti di folder ini: `test-input.css`,
  `test-index.html`, `test-output.css`).
- Build monorepo dari source TIDAK dijalankan: pemakaian normal
  tidak membutuhkannya. Catatan: root repo mematok
  `pnpm@11.9.0`, sementara VM punya pnpm 10.34.9 — build dari
  source kemungkinan akan menolak pnpm 10; itu kendala yang
  dicatat, bukan kegagalan pemakaian.
