# Leonardo

> Generator palet warna adaptif berbasis rasio kontras (Adobe). Buat skala warna yang lolos WCAG dari warna kunci dan target kontras, plus MCP server untuk agen AI.
> Sumber: https://github.com/adobe/leonardo
> Versi terverifikasi di disk: **@adobe/leonardo-contrast-colors 1.1.0** dan **@adobe/leonardo-mcp 0.1.0** (package.json) — lisensi Apache-2.0, oleh Adobe
> Status di VM ini: **TERINSTAL & TERVERIFIKASI** — 126 test ava lolos di paket contrast-colors

## Apa fungsinya

Leonardo membuat palet warna adaptif: kamu tentukan warna kunci dan rasio kontras yang diinginkan (misal 3, 4.5, 8), dan Leonardo menghasilkan skala warna yang memenuhi rasio itu terhadap background. Tujuannya membalik alur kerja biasa: kontras jadi titik awal, bukan audit sesudah warna dipilih.

Isi repo (monorepo pnpm + moon):

- **`packages/contrast-colors`** (`@adobe/leonardo-contrast-colors`): fungsi inti `generateContrastColors()`, `Theme`, `Color`, `BackgroundColor`. Dibangun di atas D3 color, dengan model penampilan warna seperti CIE CAM02.
- **`packages/mcp`** (`@adobe/leonardo-mcp`): MCP server yang mengekspos contrast-colors sebagai tools untuk Cursor, Claude Desktop, atau MCP client lain: `generate-theme`, `check-contrast`, konversi warna, dan pembuatan palet, tanpa menulis kode.
- **`docs/ui`**: aplikasi web Leonardo (https://leonardocolor.io) untuk membangun skala warna secara visual dan berbagi lewat URL.

## Kapan dipakai

- Saat pengguna membangun design system dan butuh palet yang dijamin lolos WCAG AA/AAA (rasio 4.5 untuk teks normal, 3 untuk teks besar).
- Saat butuh skala warna (misal gray100 sampai gray400) dari satu warna kunci, dengan tiap langkah punya rasio kontras yang diketahui.
- Saat membuat tema terang/gelap adaptif: satu definisi warna, lalu atur lightness, contrast, dan saturation untuk menghasilkan varian.
- Saat agen AI perlu memeriksa kontras atau membuat tema warna: pakai MCP server, tanpa menulis kode.
- Pasangan alami: **Penpot** (design token dari palet Leonardo), **ui-ux-pro-max-skill** (palet per industri, lalu validasi kontrasnya dengan Leonardo), **shadcn-ui** (token warna komponen).

## Cara pakai minimal

Instal paketnya:

```bash
npm i @adobe/leonardo-contrast-colors
```

Buat tema dari warna kunci dan rasio target:

```js
import { Theme, Color, BackgroundColor } from '@adobe/leonardo-contrast-colors';

let gray = new BackgroundColor({
  name: 'gray',
  colorKeys: ['#cacaca'],
  ratios: [2, 3, 4.5, 8]
});

let blue = new Color({
  name: 'blue',
  colorKeys: ['#5CDBFF', '#0000FF'],
  ratios: [3, 4.5]
});

let theme = new Theme({
  colors: [gray, blue],
  backgroundColor: gray,
  lightness: 97
});

let colors = theme.contrastColors; // JSON siap jadi design token / CSS variables
```

MCP server (tanpa instal, via npx):

```bash
npx @adobe/leonardo-mcp
```

Lalu daftarkan perintah itu sebagai MCP server stdio di MCP client yang dipakai.

Development dari repo ini (butuh pnpm):

```bash
pnpm install
cd packages/contrast-colors/
pnpm dev   # jalankan test sambil mengawasi perubahan
```

## Catatan pribadi buat pengguna

- Verifikasi di VM ini (2026-11-21): `pnpm install` di root GAGAL di tahap akhir karena EPERM chown pada file `human-id` (keterbatasan filesystem VM, bukan repo). Jalan keluar yang berhasil: `npm install` langsung di `packages/contrast-colors`, lalu `npx ava` menghasilkan **126 test lolos**. Contoh `Theme` dari README juga dijalankan dan menghasilkan palet gray/blue yang benar (misal gray300 `#707070` pada kontras 4.5).
- Node_modules hasil `npm install` di `packages/contrast-colors` sengaja dipertahankan supaya test bisa diulang; root `node_modules` hasil pnpm yang rusak dihapus untuk hemat disk.
- Perlu diingat: rasio yang diminta tidak selalu keluar persis (misal minta 8.58 dari biru ke putih, hasilnya sedikit di atas), karena keterbatasan ruang warna RGB. Karena WCAG mensyaratkan rasio minimum, hasil yang sedikit lebih tinggi tetap aman.
- Mendukung WCAG 2 (rasio kontras) dan WCAG 3/APCA lewat parameter `formula` di MCP server.
- Web app di https://leonardocolor.io bisa dipakai tanpa instal apa pun kalau hanya butuh membuat satu palet secara visual.
