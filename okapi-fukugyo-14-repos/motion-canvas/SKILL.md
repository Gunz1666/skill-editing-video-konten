# Motion Canvas

> **Ringkasan:** Motion Canvas adalah library TypeScript untuk membuat animasi
> 2D **dengan kode, bukan keyframe** — animasi ditulis sebagai generator
> function (`function*`) dan dijalankan di editor berbasis Vite dengan preview
> real-time di browser. Cocok untuk video penjelasan/edu (gaya 3Blue1Brown),
> motion graphics vektor, dan animasi yang disinkronkan dengan narasi.
> Repo: https://github.com/motion-canvas/motion-canvas — lisensi MIT.

## Versi yang dipelajari & diverifikasi

| Item | Versi |
| --- | --- |
| Repo yang di-clone (monorepo) | `3.17.2` (`lerna.json`, `packages/core/package.json`, `packages/2d/package.json`) |
| `@motion-canvas/core` (npm) | `3.17.2` |
| `@motion-canvas/2d` (npm) | `3.17.2` |
| `@motion-canvas/ui` (npm) | `3.17.2` |
| Node / npm di VM saat verifikasi | Node `v24.22.1`, npm `10.9.4` |

Repo ini monorepo (paket: `core`, `2d`, `ui`, `create`, `vite-plugin`,
`ffmpeg`, `player`, `template`, `docs`, `examples`, `e2e`, `internal`).
Yang dipakai sehari-hari hanya paket npm-nya — **jangan build seluruh
monorepo** (berat, tidak perlu).

## Cara instal (cara resmi)

Cara paling mudah — scaffold proyek baru (Node 16+):

```bash
npm init @motion-canvas@latest
# jawab prompt: nama proyek, TypeScript/JavaScript, exporter
# (Image sequence bawaan; Video/FFmpeg bisa dipilih juga)
cd <nama-proyek>
npm install
npm start   # editor di http://localhost:9000/
```

Instal manual ke proyek yang sudah ada:

```bash
npm install @motion-canvas/core @motion-canvas/2d
# Editor UI (opsional, ringan — hanya +4 paket):
npm install @motion-canvas/ui
# Export video MP4 langsung (opsional):
npm install @motion-canvas/ffmpeg
```

## Struktur proyek

```text
my-project/
├── vite.config.ts        # plugin motionCanvas() dari @motion-canvas/vite-plugin
├── src/
│   ├── project.ts        # makeProject({scenes: [...]}), ukuran canvas, fps
│   └── scenes/
│       ├── example.tsx       # satu scene = satu file
│       └── example.meta      # metadata scene (range, seed, timeEvents)
```

`src/project.ts`:

```ts
import {makeProject} from '@motion-canvas/core';
import example from './scenes/example?scene';

export default makeProject({
  scenes: [example],
});
```

`?scene` di akhir import itu **wajib** — tanpa itu editor tidak bisa
me-refresh preview saat file diubah.

## API inti

### `@motion-canvas/core` — alur & sinyal

| API | Fungsi |
| --- | --- |
| `makeProject({scenes})` | Merakit proyek dari daftar scene |
| `createSignal(nilaiAwal)` | Sinyal: `s()` baca, `s(x)` tulis, `s(x, durasi)` tween |
| `createRef<T>()` | Referensi ke sebuah node (`ref()` untuk mengaksesnya) |
| `yield* ...` | Menjalankan animasi di dalam generator scene |
| `all(...animasi)` | Jalankan beberapa animasi **bersamaan** |
| `sequence(durasi, ...animasi)` | Jalankan animasi berurutan dengan jeda |
| `waitFor(detik)` / `waitUntil('nama-event')` | Jeda / tunggu penanda waktu |
| `tween(durasi, fn)` | Tween kustom |
| `loop(jumlah, fn)` | Ulangi animasi |
| `easeInOutCubic`, `easeInExpo`, dll. | Fungsi easing |
| `Vector2`, `Color` | Tipe nilai kompleks (punya `createSignal` sendiri) |

### `@motion-canvas/2d` — node & scene

| API | Fungsi |
| --- | --- |
| `makeScene2D(function* (view) {...})` | Mendefinisikan satu scene 2D |
| `Circle`, `Rect`, `Line`, `Polygon` | Bentuk dasar |
| `Txt` | Teks |
| `Layout` | Wadah untuk mengatur posisi anak-anaknya |
| `Code` | Blok kode dengan highlight |
| `Img`, `Video`, `SVG` | Media |
| `Camera` | Mengatur kamera (zoom/pan) |
| `View2D`, `Node` | View scene & kelas dasar semua node |

Setiap properti node adalah sinyal: `node.fill()` membaca,
`node.fill('#e6a700')` mengubah langsung, `node.fill('#e6a700', 1)` menganimasikan
selama 1 detik, dan `.to(...)` merangkai tween berikutnya.

## Contoh minimal — satu scene (dari Quickstart resmi)

`src/scenes/example.tsx`:

```tsx
import {makeScene2D, Circle} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  const myCircle = createRef<Circle>();

  view.add(
    <Circle
      ref={myCircle}
      x={-300}
      width={140}
      height={140}
      fill="#e13238"
    />,
  );

  yield* all(
    myCircle().position.x(300, 1).to(-300, 1),
    myCircle().fill('#e6a700', 1).to('#e13238', 1),
  );
});
```

Lingkaran merah bergerak dari kiri ke kanan sambil berubah warna jadi kuning
dan kembali merah. Simpan file → preview di editor langsung berubah.

Contoh lain (dari template repo, `packages/template/src/scenes/example.tsx` —
persegi yang membesar lalu ripple):

```tsx
import {Rect, makeScene2D} from '@motion-canvas/2d';
import {
  all,
  createRef,
  easeInExpo,
  easeInOutExpo,
  waitFor,
  waitUntil,
} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  const rect = createRef<Rect>();

  view.add(
    <Rect ref={rect} size={320} radius={80} smoothCorners fill={'#f3303f'} />,
  );

  yield* waitUntil('rect');
  yield* rect().scale(2, 1, easeInOutExpo).to(1, 0.6, easeInExpo);
  rect().fill('#ffa56d');
  yield* all(rect().ripple(1));
  yield* waitFor(0.3);
});
```

## Menjalankan & merender

- **Preview:** `npm start` → buka `http://localhost:9000/` → tekan play.
  Timeline di editor bisa mengatur range playback & penanda `waitUntil`.
- **Export image sequence (bawaan):** dari editor, render jadi urutan PNG —
  cocok diimpor ke video editor.
- **Export video MP4:** pasang `@motion-canvas/ffmpeg` (FFmpeg ikut terinstal
  otomatis), lalu render dari editor.

## Kapan dipakai

- Video penjelasan/edu: diagram yang "digambar" langkah demi langkah,
  grafik, rumus, animasi algoritma — gaya 3Blue1Brown.
- Motion graphics vektor untuk intro, bumper, atau konten TikTok/YouTube.
- Animasi yang harus presisi & bisa diulang (versi kode = bisa di-git,
  di-review, dan di-generate ulang dengan parameter berbeda).

## Batasan — baca dulu sebelum memakai

1. **Butuh browser + Vite untuk preview dan render.** Editor jalan di
   `localhost:9000`; scene dieksekusi di canvas browser. Tidak ada mode
   render murni-Node yang resmi.
2. **Tidak bisa di-import mentah di Node.** Paketnya ESM dengan directory
   import (`export * from './meta'`) yang hanya dimengerti bundler
   (Vite/esbuild), bukan Node mentah — `node verify.mjs` langsung gagal
   `ERR_UNSUPPORTED_DIR_IMPORT`. Untuk sekadar memeriksa API di Node harus
   di-bundle dulu (mis. esbuild), lihat bukti verifikasi di bawah.
3. **Node tidak bisa dibuat di luar scene yang sedang jalan.** `new Circle()`
   di luar konteks scene melempar `Error: The scene is not available in the
   current context.` — node hanya boleh dibuat di dalam generator scene
   (saat scene di-play oleh editor/player).
4. **Render headless belum terbukti di VM ini.** Tidak ada file video/gambar
   hasil render yang dihasilkan dalam verifikasi ini — jangan klaim render
   berhasil sebelum ada file output nyata dari editor/browser.
5. **JSX wajib dikonfigurasi.** Scene memakai JSX (`<Circle .../>`) —
   proyek scaffold sudah mengatur `jsxImportSource`-nya; kalau bikin manual,
   ikuti template (`packages/template/` di repo ini).
6. **Berat di runtime editor, bukan di install.** Install npm-nya ringan
   (lihat bawah), tapi editor Vite + render canvas butuh browser desktop.

## Bukti verifikasi di VM ini (24 Nov 2026)

Folder kerja: `~/workspace/custom-skills/okapi-fukugyo-14-repos/mc-verify/`
(`verify.mjs` = skrip tes, `verify.bundle.mjs` = hasil bundle esbuild).

Perintah & hasil:

```bash
# 1. Clone (lalu .git dihapus sesuai instruksi)
git clone --depth 1 https://github.com/motion-canvas/motion-canvas
# -> OK, 7,0 MB

# 2. Instal (TMPDIR=~/tmp karena /tmp VM hanya 512 MB)
npm install @motion-canvas/core @motion-canvas/2d
npm install @motion-canvas/ui
npm list --depth=0
# -> @motion-canvas/2d@3.17.2, @motion-canvas/core@3.17.2,
#    @motion-canvas/ui@3.17.2 ; node_modules 73 MB

# 3. Tes import mentah di Node -> GAGAL (terduga, lihat batasan 2):
node verify.mjs
# -> Error [ERR_UNSUPPORTED_DIR_IMPORT]: Directory import
#    '.../@motion-canvas/core/lib/meta' is not supported

# 4. Tes via bundle esbuild -> BERHASIL (exit 0):
npx --yes esbuild@0.25.0 verify.mjs --bundle --platform=node \
  --format=esm --outfile=verify.bundle.mjs
node verify.bundle.mjs
# -> OK semua: core.makeProject/createSignal/createRef/all/sequence/
#    waitFor/waitUntil/tween/loop/easeInOutCubic/easeInExpo/Vector2/Color;
#    sinyal: createSignal(0)->0, s(42)->42, Vector2.createSignal OK,
#    signal(100,1) menghasilkan Tween;
#    2d.makeScene2D/Circle/Rect/Txt/Line/Layout/View2D/Node/Code/Img/
#    Video/Camera; makeScene2D() -> objek {klass, config, stack, meta,
#    plugins}; makeProject({scenes}) -> project dengan 1 scene;
#    new Circle() di luar scene melempar error yang diharapkan.
```

**Yang TIDAK berhasil / tidak dicoba:** menjalankan editor Vite
(`npm start`) dan merender satu frame/video headless — butuh browser dan
di luar jangkauan verifikasi ini; tidak ada file render yang dihasilkan.

## Dokumentasi resmi

- Quickstart: https://motion-canvas.io/docs/quickstart
- Docs: `packages/docs/docs/` di repo clone ini (getting-started, signals,
  tweening, flow, rendering, dsb.)
- Contoh scene: `packages/examples/src/scenes/` dan
  `packages/template/src/scenes/example.tsx`
- Discord: https://chat.motion-canvas.io
