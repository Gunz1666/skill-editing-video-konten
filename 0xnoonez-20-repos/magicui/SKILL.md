# Magic UI — SKILL

> **Sumber:** https://github.com/magicuidesign/magicui (lisensi MIT)
> **Versi terverifikasi:** repo **0.1.0** (root `package.json`); registry berisi **260 komponen** (dihitung dari `registry.json`, 21 Nov 2026)
> **Dipakai untuk:** komponen UI animasi siap salin-tempel (bento grid, teks animasi, kartu, efek kursor, dsb.) untuk membuat landing page/dashboard terlihat hidup tanpa menulis animasi dari nol.

## Apa ini

Magic UI adalah library komponen animasi untuk "design engineer" — komponen React + Tailwind + Framer Motion yang dipasang satu per satu lewat shadcn CLI, bukan sebagai paket npm. Idenya sama seperti shadcn/ui: **komponennya menjadi kodemu sendiri** (copy-paste ke proyek), jadi kamu bebas mengubahnya.

Contoh komponen yang ada: Bento Grid, Magic Card, Aurora Text, Morphing Text, Warp Background, Line Shadow Text, Scroll Progress, Smooth Cursor, Progressive Blur, Pointer, Lens, dan ratusan lainnya (total 260 item di registry).

## Kapan dipakai

- Landing page, dashboard, atau halaman konten yang butuh "wow factor" visual — misalnya halaman peluncuran atau cover interaktif.
- Saat sudah punya proyek React + Tailwind + shadcn/ui dan mau menambah 1–2 komponen animasi tanpa menambah library berat.
- Dipasangkan dengan shadcn/ui (komponen dasar) + Lucide (ikon) + Tailwind (styling).

## Cara pakai (minimal)

Syarat: proyek React + Tailwind yang sudah di-setup shadcn/ui (`components.json` ada). Tambah satu komponen dari registry Magic UI:

```bash
npx shadcn@latest add https://magicui.design/r/bento-grid.json
```

Lalu import dan pakai seperti komponen biasa:

```tsx
import { BentoGrid, BentoCard } from "@/components/magicui/bento-grid";
```

Daftar lengkap komponen + demo: https://magicui.design/docs

## Verifikasi (21 Nov 2026, di VM ini)

- Endpoint registry publik **terverifikasi hidup**: `https://magicui.design/r/bento-grid.json` mengembalikan JSON registry shadcn yang valid (nama, deskripsi, dependensi, daftar file).
- Source komponen **ada di repo**: `apps/www/registry/magicui/bento-grid.tsx`.
- Jumlah item registry: **260** (dihitung dari `registry.json` di repo).
- **Uji instalasi komponen LOLOS**: di proyek contoh `~/tmp/magicui-test`, perintah `npx shadcn@latest add https://magicui.design/r/bento-grid.json -y` exit 0 dan membuat `components/ui/bento-grid.tsx` + `components/ui/button.tsx` (dependensinya). Status: **TERINSTAL & TERVERIFIKASI**.
- Catatan: percobaan pertama `shadcn init -d` gagal karena CLI 4.23.0 tetap meminta nama proyek secara interaktif — solusinya membuat `components.json` + `package.json` minimal secara manual, lalu `add` berjalan tanpa prompt.

## Catatan buat pengguna

- Magic UI paling bersinar untuk landing page dan konten visual; untuk dashboard admin yang padat, pakai secukupnya (1–3 komponen animasi) supaya tidak terasa ramai.
- Karena komponen disalin ke proyek, tidak ada "update otomatis" — kalau mau versi terbaru sebuah komponen, tambahkan ulang dari registry.
- Pasangan ideal: shadcn/ui (struktur) + Magic UI (animasi) + Lucide (ikon) + Tailwind (styling) — keempatnya ada di daftar 20 repo ini.
- Repo ini juga berisi `AGENTS.md` (aturan lint Ultracite/Biome) — itu aturan kontribusi untuk repo Magic UI sendiri, bukan aturan untuk memakai komponennya.
