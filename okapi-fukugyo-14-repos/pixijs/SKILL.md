# PixiJS — HTML5 Creation Engine (2D)

> Skill ini dipelajari & diverifikasi dari repo resmi https://github.com/pixijs/pixijs
> (clone `--depth 1`, 24 Nov 2026). Versi terinstal & terverifikasi: **pixi.js@8.23.0**.
> Sumber: postingan X @okapi_fukugyo (24 Nov 2026) tentang 14 repo motion studio gratis.

## Apa itu PixiJS

**PixiJS** adalah engine 2D gratis dan open-source (lisensi MIT, oleh PixiJS Team)
untuk membuat grafis interaktif di web — game 2D, animasi, visualisasi, dan aplikasi
kreatif. PixiJS disebut "HTML5 Creation Engine" dan mengklaim sebagai library 2D
tercepat dan paling ringan untuk web: rendering memakai **WebGL** dan **WebGPU**,
dengan API yang mudah dipakai tapi tetap bertenaga.

PixiJS **bukan** engine 3D (untuk 3D pakai Three.js) dan **bukan** library chart siap
pakai — PixiJS adalah fondasi rendering 2D: kamu menggambar sprite, bentuk,
teks, dan efek sendiri di atas *scene graph*.

Fitur utama (dari README resmi):

| Fitur | Keterangan |
|---|---|
| Renderer WebGL & WebGPU | Render hardware-accelerated, lintas perangkat |
| Performa | Dioptimalkan untuk kecepatan; batching sprite otomatis |
| Asset Loader | `Assets.load()` — muat tekstur/gambar dengan promise |
| Mouse & multi-touch | Sistem event pointer lengkap (`pointerdown`, dsb.) |
| Teks fleksibel | `Text`, `BitmapText`, `HTMLText` |
| Gambar primitif & SVG | `Graphics`: rect, circle, path, fill, stroke |
| Tekstur dinamis | `RenderTexture`, spritesheet |
| Masking | Mask alpha & grafik |
| Filter | Blur, glow, dan filter kustom (shader) |
| Blend mode | Blend mode lanjutan (additive, multiply, dsb.) |

## API inti

| Kelas / Modul | Fungsi |
|---|---|
| `Application` | Titik masuk: membuat renderer + `stage` + `ticker`. `await app.init({ background, resizeTo })`, lalu `document.body.appendChild(app.canvas)` |
| `Container` | Node scene graph; menampung child, atur posisi/rotasi/skala/alpha |
| `Sprite` | Gambar dari `Texture`; `anchor`, `tint`, `width/height` |
| `Graphics` | Gambar vektor: `rect()`, `circle()`, `moveTo()/lineTo()`, `fill()`, `stroke()` |
| `Texture` | Gambar yang bisa dipakai Sprite; `Texture.WHITE` (tekstur putih 1×1 bawaan), `Texture.from(url)` |
| `Assets` | Loader aset: `await Assets.load('bunny.png')`, bundle & manifest |
| `Text` / `BitmapText` | Teks di canvas (BitmapText paling cepat untuk teks dinamis) |
| `Ticker` | Loop animasi: `app.ticker.add((time) => { ... time.deltaTime })` |
| `AnimatedSprite` | Animasi frame dari array tekstur |
| `Filters` | Efek shader pada Container/Sprite |
| `EventSystem` | Event pointer pada objek yang `eventMode = 'static'` |

## Cara instal

Tanpa API key, tanpa akun — paket publik di npm:

```bash
# Tambah ke proyek yang sudah ada (cara yang diverifikasi di VM ini)
npm install pixi.js

# Atau mulai proyek baru dengan CLI resmi
npm create pixi.js@latest
```

TypeScript: PixiJS v8 mendukung TypeScript. Untuk TS 5 tidak perlu setup tambahan
(tipe WebGPU sudah dibundel via `@webgpu/types`); untuk TS 6/7 tambahkan
`@types/web` sebagai devDependency dan atur `compilerOptions.types`.

```bash
npm install --save-dev @types/web
```

## Contoh minimal (browser)

Contoh resmi dari README — kelinci berputar:

```typescript
import { Application, Assets, Sprite } from 'pixi.js';

(async () => {
    const app = new Application();
    await app.init({ background: '#1099bb', resizeTo: window });
    document.body.appendChild(app.canvas);

    const texture = await Assets.load('https://pixijs.com/assets/bunny.png');
    const bunny = new Sprite(texture);
    bunny.anchor.set(0.5);
    bunny.x = app.screen.width / 2;
    bunny.y = app.screen.height / 2;
    app.stage.addChild(bunny);

    app.ticker.add((time) => {
        bunny.rotation += 0.1 * time.deltaTime;
    });
})();
```

## Contoh minimal (Node headless — yang jalan di VM ini)

Tanpa browser/GPU, scene graph tetap bisa dipakai: `Container`, `Graphics`,
`Sprite`, dan `Text` bisa dibuat dan dihitung bounds-nya. File uji:
`../pixijs-test/test-core.mjs` (folder terpisah di luar folder skill agar
`node_modules` tidak mengotori folder ini).

```javascript
import { Container, Graphics, Sprite, Texture, Text } from 'pixi.js';

const stage = new Container();
const g = new Graphics();
g.rect(0, 0, 100, 50).fill(0xff0000);
g.circle(150, 75, 40).fill(0x00ff00);
stage.addChild(g);

const sprite = new Sprite(Texture.WHITE); // tanpa file gambar
sprite.tint = 0x1099bb;
sprite.width = 64; sprite.height = 64;
sprite.position.set(10, 20);
stage.addChild(sprite);

const text = new Text({ text: 'Halo PixiJS', style: { fontSize: 24, fill: 0xffffff } });
stage.addChild(text);

console.log(stage.children.length); // 3
console.log(g.getBounds());         // { minX: -1, minY: -1, maxX: 201, ... }
```

## Kapan dipakai

- **Game 2D di browser** — platformer, puzzle, slot/casino-style, game edukasi.
- **Animasi & grafis interaktif** — hero section, banner animasi, infografis gerak.
- **Visualisasi data di canvas** — ribuan titik/sprite yang butuh performa (di mana DOM/SVG kewalahan).
- **Konten Mra News** — grafis interaktif/animasi untuk artikel (mis. peta, diagram bergerak).
- **Efek & filter** — blur, glow, masking, blend mode pada gambar.

## Kapan TIDAK dipakai

- Butuh 3D → pakai Three.js / Babylon.js.
- Butuh chart jadi (bar/line/donut siap pakai) → pakai ECharts / D3 (lihat skill `d3`).
- Render video di server/headless → PixiJS butuh WebGL; di VM ini render headless **tidak bisa** (lihat batasan di bawah).

## Struktur repo (yang di-clone)

- `src/` — kode sumber: `app/`, `scene/` (Sprite/Graphics/Text), `rendering/`
  (WebGL/WebGPU), `assets/`, `ticker/`, `events/`, `filters/`, `maths/` —
  modul per fitur; `src/index.ts` adalah entry point.
- `examples/` — contoh siap jalan per topik (`animated-sprite_*`, `assets_*`,
  `container_*`, `events_*`, dst., format `.ts`).
- `skills/pixijs/` — skill resmi yang dibundel repo (untuk agent coding).
- `playground/` — workspace contoh; `tests/` — unit & visual test.
- `package.json` — monorepo npm workspaces (`examples`, `playground`).

## Batasan — hasil verifikasi di VM ini (24 Nov 2026)

Lingkungan: Ubuntu 24.04, Node v24.22.1, npm 10.9.4, RAM ~7 GB, tanpa GPU,
`/tmp` 512 MB (dipakai `TMPDIR=~/tmp`).

**Yang BERHASIL (bukti di bawah):**

```text
$ npm install pixi.js        → added 12 packages, pixi.js@8.23.0
$ node test-core.mjs
Application: function / Container: function / Graphics: function
Sprite: function / Texture: function / Ticker: function
stage.children: 1
graphics bounds: {"minX":-1,"minY":-1,"maxX":201,"maxY":115, ...}
sprite: 64 x 64 pos 10 20 children: 2
text: Halo PixiJS children: 3
VERIFIKASI INTI: OK — import + Container/Graphics/Sprite/Text jalan di Node headless.
```

**Yang GAGAL — dan kenapa (jujur, bukan salah kode):**

1. `Application.init()` di Node headless → gagal dengan `document is not defined`.
   PixiJS v8 butuh DOM (`document`, `window`, canvas) untuk membuat renderer.
   Ini batasan lingkungan, bukan bug: di browser, `app.init()` jalan normal.
2. Render headless ke PNG via `@pixi/node` → **instalasi gagal, 2x percobaan**.
   Paket `gl@8.1.6` (headless-gl, dependensi native `@pixi/node`) tidak punya
   prebuilt binary untuk Node 24.22.1 (`prebuild-install: No prebuilt binaries
   found`), lalu kompilasi `node-gyp rebuild` gagal karena ekstraksi header
   Node ditolak sandbox: `TAR_ENTRY_ERROR EPERM: operation not permitted, fchown`.
   `canvas@3.2.3` sendiri berhasil terinstal; yang gagal hanya `gl`.
   Percobaan perbaikan (ekstrak header manual ke `~/.cache/node-gyp/24.22.1`)
   tetap gagal dengan error yang sama — node-gyp mengekstrak ulang sendiri.
   Akibatnya: **render ke buffer/PNG di VM ini belum bisa**. Jalur lanjut:
   render di browser (paling mudah), Node versi lama yang punya prebuilt `gl`,
   atau runtime dengan izin `fchown` (bukan sandbox ini).

**Catatan keamanan saat mengerjakan skill ini:** saat clone, runtime memberi
peringatan execution-risk (repo berisi `.husky` hooks). Sebagai mitigasi, TIDAK
ada script/perintah apa pun yang dijalankan dari dalam isi repo hasil clone
(tidak ada `npm install`/`npm run`/`git` di dalam folder repo); `.git` langsung
dihapus (`rm -rf .../pixijs/.git`, terverifikasi hilang, folder jadi 53 MB);
verifikasi dilakukan lewat paket `pixi.js` resmi dari npm registry di folder
terpisah `../pixijs-test/` (berisi `package.json`, `node_modules` 95 MB, dan
`test-core.mjs`) — folder skill `pixijs/` sendiri bersih dari `node_modules`.

## Referensi

- Situs & panduan: https://pixijs.com (Guides: https://pixijs.com/8.x/guides)
- Tutorial & contoh: https://pixijs.com/8.x/tutorials, https://pixijs.com/8.x/examples
- API docs: https://pixijs.download/release/docs/index.html
- Repo: https://github.com/pixijs/pixijs (rilis: https://github.com/pixijs/pixijs/releases)
- Lisensi: MIT
