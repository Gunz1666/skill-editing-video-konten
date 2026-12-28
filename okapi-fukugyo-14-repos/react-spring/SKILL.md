---
name: react-spring
description: react-spring — library animasi React berbasis fisika pegas (spring-physics first) untuk web, React Three Fiber, dan native. Pakai saat gerakan UI harus terasa nyata dan responsif terhadap interaksi — fade, slide, drag, transisi daftar — dengan hook deklaratif.
---

# react-spring — Animasi Fisika Pegas untuk React

- **Sumber:** https://github.com/pmndrs/react-spring
- **Dokumentasi:** https://www.react-spring.dev
- **Versi clone:** `@react-spring/web` 11.0.0-beta.2 (HEAD repo berada di jalur v11 beta) — clone `--depth 1`, 24 Nov 2026
- **Lisensi:** MIT
- **Status verifikasi:** TERVERIFIKASI 24 Nov 2026 — @react-spring/web 10.1.2 (npm latest) + react 19.3.1, render SSR OK (lihat bukti di bawah)

## Deskripsi

react-spring adalah library animasi cross-platform yang mengutamakan fisika pegas: animasi tidak didefinisikan dengan durasi kaku, melainkan dengan kekakuan/massa/redaman pegas, sehingga gerakan terasa hidup dan merespons perubahan nilai di tengah jalan (mis. drag yang dilepas, toggle yang dibatalkan). Mendukung React DOM, React Three Fiber, dan React Native lewat target terpisah.

Hook dan API inti:
- `useSpring` — satu nilai animasi (mis. opacity, x/y, scale)
- `useSprings` — banyak pegas sekaligus; `useTrail` — pegas berurutan (efek trail)
- `useTransition` — animasi masuk/keluar untuk daftar (mount/unmount)
- `useChain` — merangkai beberapa animasi; `animated` — komponen yang menerima nilai animasi
- `config` — preset pegas (`config.default`, `config.gentle`, `config.wobbly`, `config.stiff`, `config.slow`, `config.molasses`) atau `{ mass, tension, friction }` kustom
- `SpringValue` / `useSpringValue` — nilai imperatif untuk kontrol manual

Target paket: `@react-spring/web` (DOM), `@react-spring/three` (React Three Fiber), `@react-spring/native`, `@react-spring/parallax` (efek parallax).

## Cara pakai singkat

```bash
npm install @react-spring/web
# peer: react + react-dom ^16.8 || ^17 || ^18 || ^19
```

```jsx
import { animated, useSpring } from '@react-spring/web'

const FadeIn = ({ isVisible, children }) => {
  const styles = useSpring({
    opacity: isVisible ? 1 : 0,
    y: isVisible ? 0 : 24,
  })

  return <animated.div style={styles}>{children}</animated.div>
}
```

## Isi folder (37 MB)

- `README.md`, `package.json` (monorepo pnpm workspace + turbo)
- `packages/` — core, animated, shared, rafz, types, parallax, mock-raf
- `targets/` — web, three (paket yang dipublikasikan ke npm)
- `docs/`, `demo/`, `tests/`

## Kapan dipakai

- Animasi UI React: fade/slide saat scroll, transisi halaman, modal, accordion.
- Interaksi drag/geser yang terasa fisik (pegas mengikuti jari lalu kembali).
- Animasi daftar (tambah/hapus item dengan `useTransition`) dan efek trail/stagger.

## Batasan

- **Jalur v11 masih beta** (11.0.0-beta.2 di HEAD clone ini) — untuk produksi stabil, `npm install @react-spring/web` saat ini mendapat **v10.1.2** (tag `latest`, terverifikasi 24 Nov 2026); v9 sudah ketinggalan. Cek changelog sebelum memakai API baru v11.
- Build monorepo dari source butuh **pnpm 12.21 dan Node >= 26.13.1** — VM ini memakai Node 24, jadi build dari source TIDAK bisa jalan di sini; instalasi konsumen via `npm install @react-spring/web` adalah jalurnya.
- Perlu React + React DOM sebagai peer dependency; bukan library vanilla JS.
- Animasi berbasis pegas tidak punya durasi pasti — untuk sinkronisasi frame-ke-frame (mis. render video), pakai durasi + easing eksplisit atau library timeline seperti GSAP/anime.js.

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 37 MB, README + source monorepo lengkap tersimpan, folder `.git` sudah dihapus.
- **TERVERIFIKASI 24 Nov 2026** (setelah persetujuan eksplisit pengguna 24 Nov 14:41 WIB atas cek risiko eksekusi): `npm install @react-spring/web react react-dom` di folder test terpisah (`react-spring-test/`) → **@react-spring/web 10.1.2** (tag npm `latest`; tag `beta` adalah 11.0.0-beta.2 — jadi instalasi default mendapat v10 stabil, BUKAN v11 beta) + **react 19.3.1**. Test `react-spring-test/test.mjs` (renderToString komponen `FadeIn` memakai `useSpring` + `config.gentle`): HTML `<div style="opacity:0;transform:translate3d(0,24px,0)">halo react-spring</div>` — nilai `from` ter-render di SSR; `config.gentle` = `{tension:120, friction:14}`; output akhir "REACT-SPRING OK". Tidak butuh API key; gratis, MIT.
- Koreksi catatan lama: lini stabil npm saat ini adalah **v10** (10.1.2), bukan v9 — v9 sudah ketinggalan; v11 masih beta (tag `beta`).

## Satu kalimat

Gerakan UI React yang terasa nyata dengan `npm install @react-spring/web`, `useSpring()`, dan `<animated.div style={styles}>`.
