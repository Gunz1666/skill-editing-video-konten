# Hairline — /hairline-create & /hairline-adopt

- **Nama:** hairline (skill `hairline-create` + `hairline-adopt`)
- **Sumber:** https://hairline.lucasmarkes.com/skills
- **Repo:** https://github.com/lucasmarkes/hairline
- **Pembuat:** Lucas Marques (lucasmarkes)
- **Lisensi:** MIT (Copyright (c) 2026 Lucas Marques)
- **Tanggal disimpan:** 2026-11-23
- **Ukuran folder:** 192K

## Deskripsi

Dua skill yang mengubah ide atau file SVG menjadi gambar line-art isometrik yang interaktif — satu file HTML mandiri tanpa dependensi, bisa dibuka dari disk, lengkap dengan slider intensitas, saklar tema, dan tombol play yang memandu tur. `/hairline-create` menggambar dari ide (metafora); `/hairline-adopt` mengadopsi SVG yang sudah ada (ikon/logo/ilustrasi) dan membangun ulang sebagai gambar interaktif di engine Hairline — tanpa menjiplak SVG dan tanpa menganimasikan SVG aslinya.

Cara kerjanya: 1) Concepts — ditawarkan 2–3 konsep (objek, apa yang dilakukan pointer, apa yang dikatakan readout), pengguna pilih satu; 2) Build — hanya gambar yang ditulis, engine + halaman ditempel apa adanya; 3) Check — script memeriksa file terhadap aturan, lalu agent melihatnya di browser; 4) Hand over — dapat halaman + metafora + aturan yang dipakai; 5) Adjust — minta perubahan sambil dipakai.

## Isi folder

Konten skill lengkap diunduh dari repo (file teks, tidak dieksekusi):

- `hairline-create/` — `SKILL.md`, `concepts.md`, `rules.md`, `look.md`, `source.md`, `kernel.js` (engine), `build.mjs`, `look.mjs`, `read.mjs`, `validate.mjs`, `bench.html`, `examples-riffle.js`, `examples-terrain.js`
- `hairline-adopt/` — `SKILL.md`
- `README.md`, `LICENSE` (MIT)

## Cara pakai

Pasang di agent (Claude Code, Cursor, Codex, dll.):

```bash
npx skills add lucasmarkes/hairline
```

Satu perintah memasang kedua skill. Tidak ada `npm install`; Node hanya diperlukan untuk menjalankan script pemeriksaan.

Contoh pemakaian:

```
/hairline-create a sales funnel
```

```
/hairline-create a rate limiter
```

```
/hairline-adopt deploy.svg the pointer's height is the thrust; raised high enough, the rocket lifts off
```

```
/hairline-adopt firecrawl.svg the flame reads a page: point down it, and each part peels off onto a sheet of markdown
```

Hasilnya: file `hairline-<nama>.html` — satu file, tanpa dependensi.

## Status verifikasi

**DOKUMENTASI SAJA (konten skill lengkap tersimpan)** — halaman https://hairline.lucasmarkes.com/skills berhasil di-fetch lengkap, dan seluruh file kedua skill diunduh dari repo GitHub (12 file terverifikasi ada). File engine (`.js`/`.mjs`) tersimpan sebagai teks referensi dan **tidak dijalankan** di VM ini. Belum diuji membuat satu figur nyata (`/hairline-create ...` + cek di browser). Tidak butuh API key.

## Yang masih butuh

- Uji nyata: jalankan `/hairline-create` untuk satu ide (mis. corong penjualan Mra News) lewat agent yang membaca skill ini, lalu buka HTML hasilnya di browser dan cek interaksinya.
- Perhatian: contoh di situs memakai merek perusahaan (Firecrawl, Resend, Linear, Cursor) sebagai tribut — merek itu milik pemiliknya; jangan pakai logo orang lain untuk konten komersial tanpa izin.

## Verifikasi 23 Nov 2026

- **Engine/kit: TERINSTAL & TERVERIFIKASI (uji nyata build + validate).** Di `hairline-create/`, dengan Node v24.22.1:
  - `node build.mjs examples-riffle.js ~/workspace/custom-skills/nanajiang-20-repos/test-js/hairline-riffle.html` → exit 0, file 43 KB.
  - `node build.mjs examples-terrain.js .../test-js/hairline-terrain.html` → exit 0, file 40 KB.
  - `node validate.mjs .../test-js/hairline-riffle.html` → exit 0: `ok .../hairline-riffle.html: kernel and bench intact, and the figure passes the static checks. Now the look: look.md.`
  - `node validate.mjs .../test-js/hairline-terrain.html` → exit 0, `ok` yang sama.
  - Output HTML disimpan di `test-js/` (bukan di folder skill) agar folder skill tidak tercemar. Tidak ada `npm install` untuk skill ini (tanpa dependensi, sesuai SKILL.md).
- Status lama "DOKUMENTASI SAJA ... file engine tidak dijalankan" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
