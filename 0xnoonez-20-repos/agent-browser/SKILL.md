# agent-browser

> Skill ini ditulis sendiri dari README dan AGENTS.md repo
> vercel-labs/agent-browser (clone 2026-11-21, versi 0.43.0).
> Sumber: https://github.com/vercel-labs/agent-browser
> Lisensi: Apache-2.0. Bahasa: Rust (CLI native) dengan wrapper npm.

## Apa fungsinya

agent-browser adalah CLI otomasi browser untuk AI agent. Satu perintah
membuka halaman, membaca halaman sebagai accessibility tree yang ringkas,
lalu bertindak pada elemen lewat ref seperti `@e1`. Browser tetap terbuka
di daemon latar antara perintah, jadi tiap langkah hanya satu shell call
yang pendek. Browser bawaan adalah Chrome for Testing.

## Kapan dipakai

- Buka halaman web dan baca isinya sebagai teks terstruktur, bukan HTML
  mentah.
- Klik, isi form, tekan tombol, dan cek hasil navigasi selangkah demi
  selangkah.
- Ambil screenshot atau PDF dari sebuah halaman.
- Uji alur situs, dashboard, atau halaman hasil kerja sendiri.
- Sajikan browser sebagai MCP server untuk klien MCP lewat stdio.

## Cara pakai minimal

Instal global dari npm, lalu unduh Chrome for Testing (sekali saja):

```bash
npm install -g agent-browser
agent-browser install
```

Di Linux, tambah flag berikut agar library sistem browser ikut terpasang:

```bash
agent-browser install --with-deps
```

Tanpa instalasi global, bisa langsung lewat npx:

```bash
npx agent-browser open example.com
```

Alur inti:

```bash
agent-browser open example.com
agent-browser snapshot -i
agent-browser click @e1
agent-browser get url
agent-browser close
```

Contoh snapshot untuk `example.com`:

```
- link "Learn more" [ref=e1]
```

Ref hanya berlaku untuk snapshot saat itu. Setelah navigasi atau
perubahan DOM, ambil snapshot baru sebelum memakai ref lagi.
Selain ref, selector CSS, teks, XPath, dan semantic locator juga bisa
dipakai, contoh: `agent-browser find role button click --name "Submit"`.

Perintah yang sering dipakai:

| Keperluan | Perintah |
| --- | --- |
| Navigasi dan baca | `open`, `back`, `forward`, `reload`, `read`, `snapshot`, `get`, `is` |
| Interaksi | `click`, `fill`, `type`, `press`, `hover`, `select`, `scroll`, `drag`, `upload`, `find` |
| Menunggu | `wait` |
| Tangkapan | `screenshot`, `pdf`, `record`, `download`, `diff` |
| State halaman | `cookies`, `storage`, `network`, `set`, `eval` |
| Tab dan frame | `tab`, `frame`, `dialog` |
| Debug | `console`, `errors`, `inspect`, `trace`, `vitals` |
| Sesi dan auth | `session`, `state`, `auth`, `profiles` |
| Setup | `install`, `upgrade`, `doctor`, `connect`, `close` |

Skill bawaan CLI (selalu cocok dengan versi terpasang):

```bash
agent-browser skills get core
agent-browser skills list
agent-browser mcp
```

## Aturan rumah repo ini (dari AGENTS.md)

- Proyek ini memakai pnpm, bukan npm atau yarn, untuk pengembangan
  dari source. Build dari source butuh Node.js 24 atau lebih baru,
  pnpm 11 atau lebih baru, dan Rust.
- Jangan pakai emoji di kode, output, atau dokumentasi.
  Simbol Unicode seperti centang dan panah masih boleh.
- Jangan pakai double hyphen atau em dash sebagai tanda pisah
  di dokumentasi, tulis ulang kalimatnya.
- Flag CLI selalu kebab-case, contoh `--auto-connect`, bukan camelCase.
- Sesi: tiap `--session` punya daemon dan browser sendiri. Daemon
  menutup browser headless dan keluar setelah satu jam tanpa perintah,
  dan menyimpan state dulu bila session persistence dikonfigurasi.

## Catatan pribadi buat pengguna

- Ini alat riset dan QA yang praktis: buka halaman hasil kerja
  (dashboard, landing page, halaman Zealy atau marketplace), baca
  snapshotnya, klik alurnya, lalu screenshot untuk bukti.
- Untuk sekadar membaca halaman publik, cara ini lebih terstruktur
  daripada fetch HTML mentah karena snapshotnya sudah berupa
  accessibility tree yang ringkas.
- Jangan login ke layanan apa pun lewat tool ini tanpa arahan
  eksplisit, dan perhatikan vault auth serta allowlist domain
  di dokumentasi Security repo.
- Pasangannya OpenDesign: setelah membangun dashboard atau halaman,
  buka hasilnya dengan `agent-browser open` lalu `snapshot` untuk
  memeriksa teks dan tombolnya benar-benar tampil seperti rencana.
- Catatan versi: `package.json` repo mematok `pnpm@11.1.3`, sementara
  VM ini punya pnpm 10.34.9 di `~/.npm-global/bin`. Instal dari npm
  (`npm install -g agent-browser`) tidak butuh pnpm, tapi build dari
  source akan butuh pnpm 11.

## Status verifikasi di VM ini (2026-11-21)

- Repo di-clone `--depth 1` dari GitHub dan `.git` dihapus.
- CLI TERINSTAL & TERVERIFIKASI (lewat npm, bukan build dari source):
  `npx agent-browser@0.43.0 --help` exit 0 (menampilkan daftar
  perintah lengkap), `--version` mencetak `agent-browser 0.43.0`,
  `skills list` exit 0 (10 skill: core, electron, slack, dogfood,
  modern-web-guidance, protected-vercel-deployments, vercel-sandbox,
  webmcp-gen, derive-client, agentcore), dan `doctor` jalan:
  CLI 0.43.0 linux x86_64 pass, ffmpeg 8.1.2 pass, 137,3 GB bebas.
- BLOKIR SEBAGIAN: Chrome for Testing belum terpasang.
  `agent-browser install` mengunduh Chrome 158.0.8127.36 (198 MB)
  dan gagal 3x percobaan dengan "Download error: operation timed
  out" (maksimal tercapai ~89 MB / 45%). Percobaan kedua
  (`agent-browser install` diulang; total 6x percobaan unduh)
  gagal dengan cara yang sama, EXIT=1. `doctor` memastikan:
  "No Chrome binary found", launch test gagal. CDN Chrome for
  Testing terjangkau (HTTP 200, 198 ms), jadi penyebabnya koneksi
  yang tidak stabil untuk file besar, bukan pemblokiran. Akibatnya
  perintah yang butuh browser sungguhan (`open`, `snapshot`,
  `screenshot`) BELUM bisa diuji. Coba lagi `agent-browser install`
  saat koneksi membaik.
- Build dari source TIDAK dijalankan dan TIDAK dibutuhkan untuk
  pemakaian (paket npm sudah berisi biner). Catatan: `package.json`
  mematok `pnpm@11.1.3`, sementara VM punya pnpm 10.34.9, jadi build
  dari source akan butuh pnpm 11; instalasi via npm/npx tidak
  terdampak.
  mengunduh Chrome for Testing dan catat hasilnya. Jangan login ke
  layanan apa pun selama verifikasi.
