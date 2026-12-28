# shadcn/ui

> Skill ini ditulis sendiri dari README repo dan skill bawaan repo
> shadcn-ui/ui (clone 2026-11-21, CLI `shadcn` 4.23.0).
> Sumber: https://github.com/shadcn-ui/ui
> Lisensi: MIT. Bahasa: TypeScript. Dokumen: https://ui.shadcn.com/docs

## Apa fungsinya

shadcn/ui BUKAN library komponen biasa: komponennya disalin sebagai
kode sumber ke dalam proyekmu sendiri lewat CLI, lalu kamu yang
memiliki dan mengubah kodenya. Satu perintah `add` memasang satu
komponen (mis. Button, Dialog, Card) beserta dependensinya, util
`cn()`, dan variabel CSS temanya. Repo ini adalah monorepo sumbernya:
aplikasi docs (`apps/v4`), paket CLI (`packages/shadcn`, versi 4.23.0),
registry komponen, template, dan skill bawaan agent di `skills/shadcn/`
(`SKILL.md`, `cli.md`, `customization.md`, `design-system.md`,
`registry.md`, aturan di `rules/`).

## Kapan dipakai

- Membangun dashboard, situs, atau aplikasi web dan butuh komponen UI
  yang rapi, konsisten, dan bisa diubah total gayanya.
- Menambah komponen satu per satu ke proyek React/Next.js yang sudah
  memakai Tailwind CSS, tanpa mengunci ke satu library komponen.
- Membangun design system sendiri dari preset (`apply --preset`) atau
  dari spesifikasi brand (`DESIGN.md`) — lihat `skills/shadcn/`.
- Mencari komponen dulu sebelum menulis UI sendiri
  (`shadcn search`), termasuk dari registry komunitas.

## Cara pakai minimal

Tidak perlu meng-clone repo ini untuk memakai shadcn/ui — CLI-nya
diambil dari npm. Di dalam proyek (React/Next.js + Tailwind):

```bash
npx shadcn@latest init
```

Perintah `init` memasang dependensi, menambahkan util `cn()`,
mengonfigurasi Tailwind CSS, dan menyiapkan variabel CSS tema.
Lalu tambah komponen:

```bash
npx shadcn@latest add button
npx shadcn@latest add alert-dialog
```

Tanpa argumen, `add` menampilkan daftar semua komponen yang tersedia:

```bash
npx shadcn@latest add
```

Buat proyek baru dari awal (dibuka lewat web untuk memilih design
system dan framework):

```bash
npx shadcn@latest create
```

Ganti preset desain pada proyek yang sudah ada (menimpa konfigurasi
preset, memasang ulang komponen, memperbarui font dan variabel CSS):

```bash
npx shadcn@latest apply --preset <kode-preset>
```

Cek konfigurasi dan komponen yang sudah terpasang di proyek:

```bash
npx shadcn@latest info
npx shadcn@latest info --json
```

Cari komponen di registry sebelum menulis UI sendiri:

```bash
npx shadcn@latest search <kata-kunci>
npx shadcn@latest docs <nama-komponen>
```

Pakai runner paket proyek, bukan selalu `npx`: `pnpm dlx shadcn@latest`
untuk proyek pnpm, `bunx --bun shadcn@latest` untuk proyek Bun.

## Aturan penting (dari skill bawaan repo, `skills/shadcn/`)

- Pakai komponen yang sudah ada dulu; komposisi, jangan menemukan
  ulang — halaman Settings = Tabs + Card + form, dashboard =
  Sidebar + Card + Chart + Table.
- Pakai varian bawaan (`variant="outline"`, `size="sm"`) sebelum
  menulis gaya sendiri; pakai warna semantik (`bg-primary`,
  `text-muted-foreground`), jangan nilai mentah (`bg-blue-500`).
- `className` untuk layout, bukan styling; jangan menimpa warna atau
  tipografi komponen. Pakai `flex` + `gap-*`, bukan `space-x-*` /
  `space-y-*`. Pakai `size-10`, bukan `w-10 h-10`.
- Form memakai `FieldGroup` + `Field`; `InputGroup` memakai
  `InputGroupInput`/`InputGroupTextarea`; pilihan 2–7 opsi memakai
  `ToggleGroup`. Dialog, Sheet, dan Drawer wajib punya Title
  (`DialogTitle` dst., boleh `className="sr-only"`).
- `Avatar` selalu butuh `AvatarFallback`; `Button` tidak punya
  `isPending`/`isLoading` — gabungkan `Spinner` + `disabled`.
- Detail lengkap ada di `skills/shadcn/rules/`: `styling.md`,
  `forms.md`, `composition.md`, `icons.md`, `base-vs-radix.md`,
  `chat.md`.

## Catatan pribadi buat pengguna

- Ini fondasi komponen untuk dashboard dan situs kontenmu: pasang
  sekali dengan `init`, lalu tambah komponen seperlunya — kodenya
  jadi milikmu dan bisa diubah sesuka hati, tidak seperti library
  komponen yang terkunci.
- Pasangan langsungnya Tailwind CSS (skill `tailwindcss` di folder
  sebelah): shadcn mengatur komponen, Tailwind mengatur utility
  dan tema. Keduanya sudah ada di VM ini.
- Untuk gaya yang "tidak terlihat seperti buatan AI", gabungkan
  dengan ui-ux-pro-max-skill (palet + pasangan font) dan aturan
  styling di atas — jangan menimpa warna komponen dengan nilai mentah.
- Repo ini monorepo besar (docs + CLI + registry + template).
  `package.json` di root hanya placeholder privat versi `0.0.1`;
  versi yang berlaku adalah CLI `shadcn` 4.23.0
  (`packages/shadcn/package.json`). Jangan menjalankan
  `pnpm install` di root kecuali memang mau mengembangkan shadcn
  sendiri — pemakaian normal cukup `npx shadcn@latest`.

## Status verifikasi di VM ini (2026-11-21)

- Repo di-clone `--depth 1` dari GitHub dan `.git` dihapus.
- CLI terverifikasi lewat npm (bukan dari build source repo):
  `npx shadcn@latest --help` exit 0 dan menampilkan bantuan CLI
  (init, create, apply, add, diff, docs, view, search, migrate,
  eject, info, build, mcp, preset, registry), dan
  `npx shadcn@latest --version` mencetak `4.23.0`.
- Build monorepo dari source TIDAK dijalankan: pemakaian normal
  tidak membutuhkannya, dan root memakai pnpm 10.33.4 yang cocok
  dengan pnpm 10.34.9 di VM.
