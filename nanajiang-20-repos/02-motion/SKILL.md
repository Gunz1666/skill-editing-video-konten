# Motion — animation library (JS, React, Vue)

- **Nama:** Motion (dulu Framer Motion)
- **Sumber:** https://github.com/motiondivision/motion
- **Situs/dokumen:** https://motion.dev
- **Pembuat:** Motion B.V. (Matt Perry)
- **Lisensi:** MIT (`LICENSE.md`, Copyright (c) 2024 Motion B.V.)
- **Tanggal disimpan:** 2026-11-23
- **Ukuran folder:** 542M (clone `--depth 1` — monorepo besar)

## Deskripsi

Library animasi open-source untuk JavaScript, React, dan Vue. API sederhana, hybrid engine (JavaScript + native browser API, GPU-accelerated, sampai 120fps), TypeScript, tree-shakable. Fitur: spring physics, gestures (drag/hover/tap), layout animation, scroll-linked effects, timelines, layout transitions. Framer Motion sekarang bernama Motion — import dari `motion/react`, bukan `framer-motion`.

## Isi folder

Clone lengkap monorepo (bukan package kecil):

- `packages/motion/` — package utama (re-export framer-motion)
- `packages/framer-motion/` — kode React
- `packages/motion-dom/` — library vanilla JS
- `packages/motion-utils/` — fungsi murni + easing
- `dev/` — aplikasi dev (html, react, next, remix)
- `tests/` — suite Playwright/Cypress/Jest
- `plans/` — dokumen rencana fitur

## Cara pakai

Untuk proyek baru, TIDAK perlu repo sebesar ini — cukup install package dari npm:

```bash
# React / JavaScript
npm install motion

# Vue
npm install motion-v
```

Contoh pemakaian:

```jsx
import { motion } from "motion/react"

function Component() {
  return <motion.div animate={{ x: 100 }} />
}
```

```js
import { animate } from "motion"
animate("#box", { x: 100 })
```

## Status verifikasi

**BLOKIR — verifikasi install/test belum bisa dilakukan.** Source code lengkap tersimpan di folder ini (clone `--depth 1` berhasil, 542M, `package.json` + README terbaca). Namun perintah verifikasi yang diminta tugas (`npm install --dry-run` / proyek hello-world + test import/build) **tidak dijalankan**: hasil clone ini gagal pemeriksaan risiko eksekusi sistem, sehingga perintah git/npm/build/test di dalam folder ini dilarang sampai pengguna menyetujui secara eksplisit. Jadi status jujurnya: **DOKUMENTASI SAJA (source lengkap), instalasi & test BELUM TERVERIFIKASI**.

## Yang masih butuh

- **Persetujuan pengguna** untuk melanjutkan verifikasi eksekusi (install `motion` dari npm di proyek kecil terpisah + test import/build). Tanpa itu, jangan jalankan `npm install`/`yarn`/`turbo` di dalam folder ini.
- Catatan: repo ini 542M karena monorepo + histori dev; untuk pemakaian normal cukup `npm install motion` (KB-an), tidak perlu folder ini.
- Repo memakai yarn + turbo + lerna (`package.json`: `build: turbo run build`, `test: turbo run test`); instalasi penuh monorepo berat dan tidak disarankan di VM ini.

## Verifikasi 23 Nov 2026

- **Paket npm `motion`: TERINSTAL & TERVERIFIKASI (bukan dari repo 542 MB).** Proyek uji `test-js/`: `npm install motion` → **motion@14.14.0**. Test `node test.mjs`: `import { animate } from 'motion'` → `animate: function`, exit 0. Repo monorepo 542 MB di folder ini TIDAK diinstal/di-build (berat, pakai yarn+turbo).
- **File engine/kit di folder ini:** tidak ada `build.mjs`/`validate.mjs` di root 02-motion (AGENTS.md: test via Jest/Cypress/Playwright, `yarn test`). File di `scripts/` hanya `generate-changelog.js`, `notify-slack.js`, `push-to-site.js` (rilis/ops — TIDAK dijalankan, karena akan menghubungi Slack/situs). Yang dijalankan: `node --check scripts/generate-changelog.js` → exit 0 (cek sintaks saja).
- Status lama "BLOKIR — verifikasi install/test belum bisa dilakukan" sudah tidak berlaku untuk paket npm: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
