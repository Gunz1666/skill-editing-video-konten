# Lucide — SKILL

> **Sumber:** https://github.com/lucide-icons/lucide (lisensi ISC — gratis untuk komersial dan personal)
> **Versi terverifikasi:** `lucide-react` **1.77.0** (npm registry, 21 Nov 2026); repo berisi **1.600+ ikon SVG** (4.196 file di folder `icons/`)
> **Dipakai untuk:** ikon yang bersih dan konsisten di UI web/aplikasi — pengganti emoji dan ikon asal-asalan di dashboard, landing page, dan deck.

## Apa ini

Lucide adalah library ikon open source (fork dari Feather Icons) dengan 1.600+ ikon vektor bergaya konsisten: garis tipis 2px, sudut membulat, grid 24×24. Tersedia sebagai paket untuk hampir semua framework, plus file SVG mentah dan plugin Figma.

Paket resmi:

| Paket | Untuk |
|---|---|
| `lucide` | JavaScript vanilla |
| `lucide-react` | React |
| `lucide-vue` / `@lucide/vue` | Vue |
| `@lucide/svelte` | Svelte |
| `lucide-solid` | Solid |
| `lucide-preact` | Preact |
| `lucide-react-native` | React Native |
| `@lucide/angular` | Angular |
| `@lucide/astro` | Astro |
| `lucide-static` | File SVG mentah |

## Kapan dipakai

- Setiap UI yang butuh ikon: tombol, menu, kartu fitur, status, navigasi.
- Dipasangkan dengan shadcn/ui, Tailwind, Magic UI, atau Astryx — keempatnya memakai Lucide sebagai ikon bawaan/anjuran.
- Saat butuh ikon yang tampil tajam di semua ukuran (SVG, bukan PNG).

## Cara pakai (minimal)

React:

```bash
npm install lucide-react
```

```tsx
import { Rocket, Heart, Search } from "lucide-react";

<Rocket size={24} color="#e5484d" />
```

Vanilla JS:

```bash
npm install lucide
```

```js
import { createIcons, Rocket } from "lucide";
createIcons({ icons: { Rocket } });
// lalu: <i data-lucide="rocket"></i>
```

SVG mentah: semua ikon ada di `lucide/icons/*.svg` di repo ini (atau paket `lucide-static`).

Kustomisasi umum: `size`, `color`, `strokeWidth` (ketebalan garis), `className`.

## Verifikasi (21 Nov 2026, di VM ini)

- `lucide-react@1.77.0` **terinstal dari npm dan teruji**: ikon `Rocket` dan `Heart` berhasil di-render menjadi SVG lewat `ReactDOMServer.renderToStaticMarkup` (panjang SVG 564 dan 401 karakter) di folder test `~/tmp/lucide-test`.
- Repo clone berisi 4.196 file ikon di `lucide/icons/`.
- Status: **TERINSTAL & TERVERIFIKASI**.

## Catatan buat pengguna

- Lucide **tidak menerima logo brand** (Google, X, dsb.) — itu kebijakan resmi mereka karena alasan legal dan konsistensi. Untuk logo brand, pakai `simple-icons` atau SVG resmi brand tersebut.
- Ikon Lucide adalah pasangan alami shadcn/ui: hampir semua contoh shadcn memakai Lucide, jadi keduanya terasa seperti satu sistem.
- Cari ikon di https://lucide.dev/icons/ — ketik kata kunci (mis. "rocket", "wallet", "chart") dan salin nama komponennya.
- Lisensi ISC sangat permisif: bebas dipakai komersial tanpa atribusi wajib (atribusi tetap dihargai).
