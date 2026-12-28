# D3.js — Data-Driven Documents

> Skill ini dipelajari & diverifikasi dari repo resmi https://github.com/d3/d3
> (clone `--depth 1`, 24 Nov 2026). Versi terinstal & terverifikasi: **d3@7.9.2**.
> Sumber: postingan X @okapi_fukugyo (24 Nov 2026) tentang 14 repo motion studio gratis.

## Apa itu D3

**D3 (D3.js)** adalah library JavaScript gratis dan open-source (lisensi ISC, dibuat
Mike Bostock, 2011) untuk memvisualisasikan data di web. D3 **bukan** library chart
siap pakai — D3 adalah *toolbox low-level* berbasis standar web (SVG, Canvas, DOM):
kamu merangkai primitif-primitifnya sendiri untuk membuat grafik yang sepenuhnya
kustom. Karena itu D3 sudah lebih dari satu dekade menjadi standar infografis di
ruang redaksi situs berita — dan sangat relevan untuk proyek **Mra News** (grafik
tren, peta, diagram hasil pemilu/survei, dll.).

D3 bukan satu monolit, melainkan **30 modul** terpisah yang dibundel jadi satu
paket `d3`. Tiap modul bisa dipakai sendiri-sendiri.

## Modul-modul inti

| Modul | Fungsi |
|---|---|
| `d3-selection` | Memilih & memanipulasi elemen DOM/SVG (pola data-join: `enter`/`update`/`exit`) |
| `d3-scale` | Skala pemetaan data → posisi/warna: `scaleLinear`, `scaleTime`, `scaleBand`, `scaleOrdinal`, `scaleLog`, `scaleUtc` |
| `d3-shape` | Generator path SVG: `line`, `area`, `arc`, `pie`, `stack`, kurva (`curveMonotoneX`, dll.) |
| `d3-array` | Olah data: `max`, `min`, `sum`, `mean`, `extent`, `bin`, `group`, `rollup` |
| `d3-axis` | Sumbu grafik: `axisBottom`, `axisLeft`, `axisTop`, `axisRight` |
| `d3-transition` | Animasi/transisi antar state (butuh DOM) |
| `d3-format` | Format angka: `format(",")`, `format(".2%")` |
| `d3-time` / `d3-time-format` | Waktu & format tanggal (`timeParse`, `timeFormat`) |
| `d3-color` / `d3-interpolate` | Warna & interpolasi (gradasi, transisi warna) |
| `d3-scale-chromatic` | Skema warna kategorial & sekuensial (`schemeCategory10`, `interpolateBlues`) |
| `d3-dsv` / `d3-fetch` | Baca CSV/TSV/JSON (`csv`, `json`) |
| `d3-geo` | Proyeksi peta geografis (peta Indonesia, choropleth) |
| `d3-hierarchy` | Treemap, tree, pack, sunburst |
| `d3-force` | Simulasi gaya untuk network graph |
| `d3-brush` / `d3-drag` / `d3-zoom` | Interaksi: seleksi area, drag, zoom/pan |
| `d3-contour` / `d3-delaunay` | Kontur & triangulasi (heatmap, Voronoi) |
| `d3-ease` / `d3-timer` / `d3-random` | Easing, timer, angka acak |

## Cara instal

Tanpa API key, tanpa akun. Butuh Node ≥ 12 (di VM ini Node v24.22.1, npm 10.9.4).

```bash
npm install d3          # bundel lengkap (30 modul)
# atau modul tertentu saja:
npm install d3-scale d3-shape d3-array
```

Di browser (tanpa build step), lewat CDN sebagai ES module:

```html
<script type="module">
import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7/+esm";
</script>
```

## Contoh minimal (Node, tanpa DOM)

Modul inti (`d3-array`, `d3-scale`, `d3-shape`, `d3-format`, `d3-color`) murni
JavaScript dan **jalan di Node tanpa DOM** — cukup untuk menghitung path SVG
di server lalu mengirim SVG-nya ke halaman Mra News. File bukti verifikasi:
`verify/test-d3.mjs` (sudah dijalankan, semua modul OK).

```js
import * as d3 from "d3";

const data = [12, 45, 30, 78, 52, 90, 23];

// 1. Olah data
console.log(d3.max(data), d3.sum(data), d3.mean(data)); // 90 330 47.14

// 2. Skala: data -> koordinat piksel
const x = d3.scaleLinear().domain([0, data.length - 1]).range([0, 600]);
const y = d3.scaleLinear().domain([0, d3.max(data)]).range([300, 0]);

// 3. Generator path garis (SVG)
const line = d3.line()
  .x((d, i) => x(i))
  .y((d) => y(d))
  .curve(d3.curveMonotoneX);

const path = line(data);
// "M0,260C33.333,205,..."  <- string path SVG siap dipakai

// 4. Rakit SVG lengkap tanpa DOM
const svg = `<svg width="640" height="340" xmlns="http://www.w3.org/2000/svg">
  <path d="${path}" fill="none" stroke="steelblue" stroke-width="2"/>
</svg>`;
```

## Contoh grafik bar (Node + jsdom, butuh DOM)

`d3-selection`, `d3-axis`, dan `d3-transition` butuh DOM. Di Node, pakai
`jsdom` (`npm install jsdom`). File bukti: `verify/test-dom.mjs` (sudah
dijalankan, output SVG bar chart benar).

```js
import * as d3 from "d3";
import { JSDOM } from "jsdom";

const dom = new JSDOM(`<!DOCTYPE html><body></body>`);
const body = d3.select(dom.window.document.body);

const svg = body.append("svg").attr("width", 300).attr("height", 100);
svg.selectAll("rect").data([10, 40, 25]).join("rect")
  .attr("x", (d, i) => i * 60)
  .attr("y", d => 100 - d)
  .attr("width", 50)
  .attr("height", d => d)
  .attr("fill", "steelblue");

console.log(body.html()); // string SVG lengkap
```

Di browser, pola yang sama tanpa jsdom — `d3.select("body")` langsung bekerja,
lalu tambahkan axis:

```js
const x = d3.scaleBand().domain(["A", "B", "C"]).range([0, 300]).padding(0.1);
svg.append("g").call(d3.axisBottom(x));
```

## Kapan dipakai

- **Infografis Mra News:** grafik garis tren (harga, kurs, kasus), bar chart
  hasil survei/pemilu, donut chart, peta choropleth Indonesia (`d3-geo`),
  timeline interaktif — semuanya bisa digenerate sebagai SVG statis di server
  (tanpa DOM) atau interaktif di browser.
- **Dashboard data:** grafik yang update live dari data JSON/CSV.
- **Grafik kustom** yang tidak bisa dibuat library chart siap pakai (mis. bentuk
  aneh, animasi transisi antar dataset, network graph).

## Batasan

- **Bukan chart instan:** tidak ada `d3.barChart(data)` — tiap grafik dirakit
  dari primitif, jadi butuh lebih banyak kode dibanding Chart.js/ECharts.
  Kalau butuh grafik standar cepat, pertimbangkan Observable Plot
  (dibuat tim yang sama, berbasis D3) atau Chart.js.
- **Kurva belajar curam** untuk pemula, terutama pola data-join
  (`selectAll().data().join()`) dan skala.
- **Butuh DOM** untuk selection/axis/transition — di Node wajib `jsdom`
  (atau generate path SVG murni seperti contoh minimal di atas).
- **Performa:** ribuan elemen SVG bisa berat; untuk dataset sangat besar
  pakai Canvas (`d3` mendukung Canvas lewat `d3-path`) atau agregasi dulu.
- **Tidak ada styling bawaan:** semua warna/font/layout ditentukan sendiri
  (ini juga kekuatannya: kontrol penuh sesuai brand Mra News).

## Verifikasi (24 Nov 2026, VM Ubuntu 24.04, Node v24.22.1)

```bash
cd verify && npm install d3        # added 38 packages, d3@7.9.2
node test-d3.mjs                   # ALL CORE MODULES OK
npm install jsdom && node test-dom.mjs  # SELECTION+DOM OK
```

Output nyata `test-d3.mjs`: `max: 90 | sum: 330 | mean: 47.14`,
`LINE PATH: M0,260C33.333,205,...`, `ARC PATH: M0,-100A100,100,...`,
`SVG OK, length: 503 chars`. Output `test-dom.mjs`: SVG dengan 3 `<rect>`
bar yang benar. **Tidak ada kegagalan.**

## Referensi

- Repo: https://github.com/d3/d3 (v7.9.2, ISC)
- Dokumentasi: https://d3js.org — API: https://d3js.org/api
- Galeri contoh: https://observablehq.com/@d3/gallery
- Folder lokal: `~/workspace/custom-skills/okapi-fukugyo-14-repos/d3/`
  (README.md, API.md, docs/ lengkap, verify/ berisi script bukti)
