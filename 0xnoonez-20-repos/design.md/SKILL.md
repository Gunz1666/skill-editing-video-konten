# design.md

> Format spesifikasi untuk mendeskripsikan identitas visual ke coding agent: satu file `DESIGN.md` berisi design token yang bisa dibaca mesin (YAML) + alasan desain yang bisa dibaca manusia (prosa Markdown). Repo ini berisi spesifikasinya, CLI linter/exporter, dan contoh.
> Sumber: https://github.com/google-labs-code/design.md
> Versi terverifikasi di disk: **CLI `@google/design.md` 0.4.1** (`packages/cli/package.json`); **format spec versi `alpha`** (`docs/spec.md`) — lisensi Apache 2.0 (`LICENSE`)

## Apa fungsinya

DESIGN.md memberi agen pemahaman yang persisten dan terstruktur tentang sebuah design system — jadi tiap kali agen membangun UI, ia memakai warna, font, jarak, dan komponen yang sama, bukan menebak-nebak.

Satu file DESIGN.md punya dua lapisan:
1. **Token desain YAML** — nilai eksak yang bisa dibaca mesin, di front matter `---` di atas file atau blok kode ` ```yaml ` di dalam tiap section `##`.
2. **Body Markdown** — alasan desain dalam prosa, diorganisir ke dalam section `##` dengan urutan baku: Overview → Colors → Typography → Layout → Elevation & Depth → Shapes → Motion & Micro-interaction → Voice & Content Strategy → Components → Do's and Don'ts.

Contoh token (dari README upstream):

```yaml
---
name: Heritage
colors:
  primary: "#1A1C1E"
  secondary: "#6C7278"
  tertiary: "#B8422E"
  neutral: "#F7F5F2"
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 3rem
---
```

Agen yang membaca file itu akan menghasilkan UI dengan headline tinta gelap Public Sans, background limestone hangat, dan tombol CTA warna "Boston Clay". Token bisa saling merujuk (`{colors.primary}`), dikelompokkan (`colors.light.surface`), dan komponen didefinisikan sebagai pasangan token (`button-primary: { backgroundColor: "{colors.tertiary}", textColor: "{colors.on-tertiary}" }`). Referensi eksternal `@components/button.html` bisa menunjuk ke template komponen.

Repo ini berisi:
- **Spesifikasi lengkap** di `docs/spec.md` (versi alpha).
- **CLI `@google/design.md`** (paket npm, `packages/cli/`) dengan perintah `lint`, `diff`, `export`, `spec` — juga tersedia sebagai library (`import { lint } from '@google/design.md/linter'`).
- **Contoh** design system jadi di `examples/` (`atmospheric-glass`, `paws-and-paths`, `totality-festival`).

## Kapan dipakai

- Saat pengguna mau **menyeragamkan gaya visual** semua yang dibuat agen — dashboard, landing page, cover, deck — dalam satu file sumber kebenaran (`DESIGN.md`) yang dibaca tiap kali ada pekerjaan desain.
- Saat ada design system yang sudah ada dan mau **divalidasi** (token rusak? kontras gagal WCAG AA? section tidak berurutan?) atau **dibandingkan** antar versi (apa yang berubah? ada regresi?).
- Saat token desain mau **diekspor** ke Tailwind (v3 JSON / v4 CSS) atau format standar W3C Design Tokens (DTCG).
- Pasangan alaminya: skill `stitch-skills` (punya skill `extract-design-md` / `manage-design-system` yang membaca/menulis DESIGN.md), `ui-ux-pro-max-skill` (menghasilkan design system yang bisa dituangkan ke DESIGN.md), dan `theme-factory` (tema siap pakai sebagai isi awal DESIGN.md).

## Cara pakai minimal

### Instalasi CLI

```bash
npm install @google/design.md
# atau langsung tanpa instal:
npx @google/design.md lint DESIGN.md
```

Di Windows/PowerShell, pakai alias `designmd` (nama bin `design.md` bentrok dengan asosiasi file Markdown):

```bash
npx -p @google/design.md designmd lint DESIGN.md
```

Kalau muncul `npm error ENOVERSIONS`, artinya npm tidak memakai registry publik — cek `npm config get registry` (harusnya `https://registry.npmjs.org/`).

### Perintah utama

```bash
# Validasi file DESIGN.md (cek token rusak, kontras WCAG, struktur)
npx @google/design.md lint DESIGN.md
# atau dari stdin:
cat DESIGN.md | npx @google/design.md lint -

# Bandingkan dua versi design system (deteksi regresi token/prosa)
npx @google/design.md diff DESIGN.md DESIGN-v2.md

# Ekspor token ke format lain
npx @google/design.md export --format json-tailwind DESIGN.md > tailwind.theme.json
npx @google/design.md export --format css-tailwind DESIGN.md > theme.css
npx @google/design.md export --format dtcg DESIGN.md > tokens.json

# Keluarkan spesifikasi format (untuk disuntik ke prompt agen)
npx @google/design.md spec
npx @google/design.md spec --rules
```

Semua perintah menerima path file atau `-` (stdin); output default JSON. `lint` keluar dengan kode 1 kalau ada error; `diff` keluar 1 kalau terdeteksi regresi (error/warning bertambah).

### Aturan lint (11 aturan, dari README upstream)

| Aturan | Tingkat | Yang dicek |
|---|---|---|
| `broken-ref` | error | Referensi token tak terselesaikan (`{colors.primary}`), sub-token komponen tak dikenal, referensi eksternal `@` rusak |
| `missing-primary` | warning | Ada warna tapi tidak ada `primary` |
| `contrast-ratio` | warning | Pasangan background/text komponen di bawah minimum WCAG AA (4,5:1) |
| `orphaned-tokens` | warning | Token warna didefinisikan tapi tak pernah dipakai komponen |
| `missing-typography` | warning | Ada warna tapi tidak ada token tipografi |
| `section-order` | warning | Section tidak dalam urutan kanonis |
| `unknown-key` | warning | Key YAML tingkat atas yang mirip typo dari key skema (mis. `colours:`) |
| `token-like-ignored` | warning | Key tak dikenal yang nilainya mirip token (hex, font, dimensi) — kemungkinan salah eja |
| `token-summary` / `missing-sections` / `omitted-rules` | info | Ringkasan jumlah token, section opsional yang absen, validasi konfigurasi `omitted` |

## Catatan pribadi buat pengguna

- **Ini "satu file untuk menyeragamkan semua desain"** — paling berguna kalau pengguna sudah punya identitas visual yang ia suka (mis. dari tema Rialo: krem `#E8E3D5`, mint `#A9DDD3`, hitam `#010101`, font Inter). Tuangkan sekali ke DESIGN.md, lalu semua agen dan semua proyek memakainya — tidak perlu mengulang brief warna/font di tiap tugas.
- **Status format masih `alpha`** — spesifikasi, skema token, dan CLI masih aktif dikembangkan dan bisa berubah. Jangan jadikan ini satu-satunya sumber kebenaran tanpa cadangan; contoh di `examples/` adalah referensi yang bagus untuk memulai.
- Perhatian: CLI ini **belum diinstal/diuji di VM ini** — perintah `npx` di atas adalah dari README upstream, bukan hasil percobaan di sini. Kalau pengguna mau, langkah berikutnya adalah `npm install @google/design.md` lalu `lint` contoh di `examples/` untuk verifikasi nyata.
- Repo ini menyatakan: **bukan produk resmi Google** dan tidak eligible untuk Google Open Source Software Vulnerability Rewards Program.
- Status di VM ini: **DOKUMENTASI SAJA** — clone `--depth 1` (1,2M), `.git` dihapus, README + `docs/spec.md` (versi alpha) + `packages/cli/package.json` dibaca, SKILL.md ini ditulis. Tidak ada install/build/test yang dijalankan.
