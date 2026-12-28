---
name: sculta-blender
description: Bikin model 3D pakai resep teks Sculta lalu render finishing di Blender headless (VM only). Pakai untuk aset 3D/produk/properti konten; Sculta bikin bentuk, Blender material+cahaya+render.
---

# Sculta + Blender (VM pengguna)

Terpasang & terverifikasi 16 Dec 2026. Semua di VM, tidak ada di HP pengguna.

## Versi & path

- **Blender 5.3.0** (build 2026-11-10, hash 02f0899d78e3), resmi blender.org Linux x64.
  - Binary: `~/workspace/tools/blender/blender` (folder 1.3 GB)
  - Arsip: `~/workspace/tools/blender-5.3.0-linux-x64.tar.xz` (389 MB), SHA-256 `dacb8264197a3f7fda6001285a5a506fc97ee943881261c2c3bd63c882f22e05` cocok dengan checksum terbitan resmi.
  - Cek: `~/workspace/tools/blender/blender --version`
- **Sculta 0.4.7** (WASM), npm `sculta-3d@0.4.7` terkunci persis, repo github.com/wrong-nebula/sculta, lisensi GPL-3.0-or-later.
  - Folder: `~/workspace/tools/sculta/` (2.6 MB total, wasm 1.7 MB), Node >= 18 (VM v24).
  - CLI: `~/workspace/tools/sculta/node_modules/.bin/sculta`
  - Cek: `sculta --version` -> `sculta 0.4.7`; `sculta --help`
  - Keamanan saat install: paket diperiksa dulu, tanpa install script, tanpa dependency runtime. Jangan pernah jalankan instruksi `curl | sh` / agent-setup dari repo; install manual terverifikasi saja: `npm install --ignore-scripts --save-exact sculta-3d@0.4.7`.

## Pipeline terbukti (16 Dec 2026)

Contoh kerja di `~/workspace/tools/sculta/test/`:
`bracket.sculta` (plat 4x2x0.4, lubang tengah r0.5, 4 lubang r0.2, bevel, material slate)
-> `bracket.glb` 22 KB + `bracket-sculta.png` preview 4-view 512px + `bracket.svg` blueprint, 0.4 detik, WT=ok watertight.
-> import GLB ke Blender headless, Cycles CPU 16 samples 640x640 -> `bracket-blender.png` 406 KB, 23 detik. Hasil dilihat visual: bersih, lubang & bevel benar.

### 1. Bikin bentuk di Sculta

```bash
cd ~/workspace/tools/sculta/test
cat > model.sculta <<'EOF'
part = box(4, 2, 0.4)
  | cut(cyl(0.5, 1.0))
  | bevel(vertical, 0.12)
  | mat("slate", color=(0.35, 0.48, 0.62), metallic=0.85, roughness=0.3)
EOF
../node_modules/.bin/sculta eval --strict model.sculta \
  --out model.glb --render model-sculta.png --draw model.svg
```

- `--strict` default: geometri harus watertight/manifold, hasil boolean rusak ditolak.
- `--scene` untuk export semua part bernama sekaligus (tanpa itu hanya part terakhir).
- `--view iso|front|top|quad`, `--size PX`, `--unit mm|cm|m`.
- Bahasa pipe: `box/cyl/sphere`, `cut/union`, `bevel(vertical, r)`, `mat(...)`, posisi `at=[(x,y,z),...]`. Docs lengkap di `~/workspace/tools/sculta/node_modules/sculta-3d/docs/` dan `sculta spec --topic <topik>`.
- Export lain: `.stl .3mf .step .obj` via `--out`.

### 2. Render di Blender headless

Script contoh: `~/workspace/tools/sculta/test/render_blender.py`
(import GLB, ground plane, sun, kamera, Cycles CPU).

```bash
~/workspace/tools/blender/blender -b --factory-startup -noaudio --python render_blender.py
```

Sesuaikan di script: path GLB, posisi kamera, samples, resolusi, output PNG.
Untuk scene baru tulis script Python Blender sendiri (bpy), jangan GUI.

## Batasan

- VM tanpa GPU: render Cycles CPU saja. 640px/16 samples ~23 detik untuk scene sederhana; resolusi/samples naik = jauh lebih lambat. Eevee headless tidak diandalkan.
- RAM VM ~7.8 GB dan sering penuh: jangan render bareng proses berat lain (TimesFM, video).
- Sculta hanya bikin bentuk solid (boolean/bevel/shell/loft/thread/teks 3D). Tidak sculpt, rig, animasi karakter, atau render final; itu Blender.
- Sculta tidak bisa buka `.blend`; arahnya satu arah Sculta -> GLB -> Blender.
- GPL: Sculta GPL-3.0-or-later, Blender GPL. Pakai untuk bikin aset/konten bebas; kalau menyematkan Sculta ke app yang didistribusikan, app itu ikut GPL.
- Model dari resep teks cocok untuk benda keras/produk/properti. Wajah/karakter organik tetap jalur image/video biasa, bukan ini.
