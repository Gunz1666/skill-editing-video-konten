---
name: matter-js
description: matter-js — mesin fisika 2D rigid body untuk web: benda jatuh, memantul, bertabrakan, menumpuk, dengan constraint, event, dan renderer canvas. Pakai saat butuh simulasi fisika nyata di browser — game, animasi interaktif, atau demo tumpukan/benturan.
---

# matter-js — Mesin Fisika 2D untuk Web

- **Sumber:** https://github.com/liabru/matter-js
- **Dokumentasi:** https://brm.io/matter-js/docs/ — wiki: https://github.com/liabru/matter-js/wiki — demo: https://brm.io/matter-js/demo/
- **Versi clone:** 0.20.0 — clone `--depth 1`, 24 Nov 2026
- **Lisensi:** MIT
- **Status verifikasi:** TERVERIFIKASI 24 Nov 2026 — matter-js 0.20.0 (npm), simulasi jatuh OK (lihat bukti di bawah)

## Deskripsi

Matter.js adalah mesin fisika 2D rigid body murni JavaScript untuk web. Benda (kotak, lingkaran, poligon, gabungan, bentuk cekung) jatuh karena gravitasi, bertabrakan, memantul, bergesekan, dan menumpuk secara stabil dengan kekekalan momentum. Cocok untuk game, animasi interaktif, simulasi tumpukan/kehancuran, dan demo fisika.

Modul utama:
- `Engine` — dunia simulasi (gravitasi, update langkah waktu); `Runner` — loop jalan otomatis
- `Bodies` — pabrik benda: `rectangle`, `circle`, `polygon`, `trapezoid`, `fromVertices` (bentuk cekung dari titik/SVG)
- `Body` — properti & aksi per benda (massa, densitas, `restitution`/pantulan, `friction`, `setVelocity`, `applyForce`)
- `Composite` / `World` — wadah benda; `Composites` — pabrik tumpukan (pyramid, stack, chain, car, cloth, softBody)
- `Constraint` — pengikat (pegas, rantai, engsel); `MouseConstraint` — seret benda dengan mouse/sentuh
- `Render` — renderer canvas bawaan (vektor, sprite, wireframe); atau gambar sendiri dari posisi benda tiap frame
- `Events` — `collisionStart`, `collisionActive`, `collisionEnd`, `beforeUpdate`, `afterUpdate`
- `Vector`, `Query` (raycasting, region), `Sleeping` (benda tidur hemat CPU), `Resolver`/`Pairs` (detail tabrakan)

## Cara pakai singkat

```bash
npm install matter-js
# atau pakai build siap pakai dari clone ini: build/matter.js
# atau <script src="https://cdn.jsdelivr.net/npm/matter-js@0.20.0/build/matter.min.js"></script>
```

```javascript
import { Engine, Bodies, Composite, Render, Runner } from 'matter-js';

// Buat mesin + dunia
const engine = Engine.create();
const { world } = engine;

// Lantai + dua benda jatuh
const ground = Bodies.rectangle(400, 610, 810, 60, { isStatic: true });
const box = Bodies.rectangle(400, 200, 80, 80, { restitution: 0.6 });
const ball = Bodies.circle(450, 50, 40, { restitution: 0.9 });
Composite.add(world, [ground, box, ball]);

// Renderer + loop (browser)
const render = Render.create({ element: document.body, engine, options: { width: 800, height: 600 } });
Render.run(render);
Runner.run(Runner.create(), engine);

// Tanpa renderer (Node / hitung saja): Engine.update(engine, 1000 / 60);
```

## Isi folder (2,3 MB)

- `README.md`, `CHANGELOG.md`, `package.json`, `LICENSE`
- `src/` — source; `build/` — build siap pakai (`matter.js`, `matter.min.js`); `examples/` — sumber semua demo; `demo/` — aplikasi demo; `test/` — suite test

## Kapan dipakai

- Game 2D berbasis fisika (tumpuk balok, lempar bola, ketapel, mobil).
- Animasi interaktif: benda jatuh/bertabrakan mengikuti klik atau gerakan mouse.
- Simulasi untuk konten: jatuhnya logo, hujan partikel fisik, rantai/jembatan.
- Hitung lintasan/tabrikan di Node tanpa tampilan (mis. pratinjau posisi benda per frame untuk dirender ke video).

## Batasan

- Fisika 2D saja (rigid body) — bukan 3D, bukan soft-body penuh (ada `Composites.softBody`/`cloth` sederhana berbasis constraint).
- Renderer bawaan berbasis canvas 2D; untuk tampilan kustom (sprite, efek), gambar sendiri dari `body.position` / `body.angle` tiap frame.
- Langkah waktu default 16,666 ms — untuk simulasi deterministik (mis. render video frame-per-frame), panggil `Engine.update(engine, 1000/60)` manual dengan delta tetap.
- Build dari source butuh pnpm >= 11.11 dan Node >= 22.13 (VM ini Node 24 — memenuhi syarat).

## Status verifikasi (jujur)

- Clone `--depth 1` dari GitHub **berhasil**, 2,3 MB, README + source + build `build/` lengkap tersimpan, folder `.git` sudah dihapus.
- **TERVERIFIKASI 24 Nov 2026** (setelah persetujuan eksplisit pengguna 24 Nov 14:41 WIB atas cek risiko eksekusi): `npm install matter-js` di folder test terpisah (`matter-test/`) → **matter-js 0.20.0**. Test `matter-test/test.mjs` di Node v24.22.1: kotak jatuh dari y=200, setelah 60 langkah `Engine.update(engine, 1000/60)` (1 detik) mendarat di y=537,99 (lantai di y=580, kotak 80 → pusat diam ~540); bola ikut jatuh ke y=459,21; output akhir "MATTER OK". Tidak butuh API key; gratis, MIT.
- **Catatan import ESM:** matter-js adalah paket CommonJS — `import { Engine } from 'matter-js'` GAGAL (`SyntaxError: Named export not found`); pakai default import: `import pkg from 'matter-js'; const { Engine, Bodies, Composite } = pkg;`.

## Satu kalimat

Fisika 2D nyata di browser dengan `npm install matter-js`, `Engine.create()`, `Bodies.rectangle/circle()`, dan `Runner.run()`.
