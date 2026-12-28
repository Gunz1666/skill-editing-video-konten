# Blender

- **Nama:** Blender
- **Sumber:** https://github.com/blender/blender
- **Situs resmi:** https://www.blender.org
- **Lisensi:** GNU General Public License v3 (GPL-3.0) — keseluruhan Blender
  berlisensi GPL v3; file individual bisa berlisensi lain yang kompatibel.
- **Status verifikasi:** TERINSTAL & TERVERIFIKASI 23 Nov 2026 — Blender 5.3.0
  (binary resmi blender.org, portable, tanpa instal sistem).

## Verifikasi 23 Nov 2026

- **Versi:** Blender 5.3.0 (rilis 10 Nov 2026, build hash 02f0899d78e3,
  branch blender-v5.3-release, build date 2026-11-10).
- **URL unduh:** https://download.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz
  (406.944.100 byte / ~388 MB).
- **SHA-256 (resmi, file blender-5.3.0.sha256):**
  `dacb8264197a3f7fda6001285a5a506fc97ee943881261c2c3bd63c882f22e05`
  — cocok dengan hasil `sha256sum` file unduhan.
- **Persetujuan:** pengguna, 23 Nov 2026 10:43 WIB ("Ya, lanjutkan install
  yang tertunda").
- **Arsitektur VM:** x86_64, Ubuntu 24.04.5 LTS. Unduhan diekstrak ke folder
  skill ini (bukan clone repo sumber); `/tmp` hanya 512 MB jadi unduhan
  lewat `~/tmp` (`TMPDIR=~/tmp`).
- **Path binary:** `~/workspace/custom-skills/nanajiang-20-repos/07-blender/blender-5.3.0-linux-x64/blender`
- **Wrapper:** `./blender` di folder ini (script shell kecil, menjalankan
  binary di atas).
- **Uji `--version`:** OK — `Blender 5.3.0`, build date 2026-11-10.
- **Uji Python headless:** `blender -b --python-expr "import bpy;
  print(list(bpy.data.objects.keys()))"` → `['Camera', 'Cube', 'Light']`,
  engine default `BLENDER_EEVEE`.
- **Uji render:** scene default, 320x240, engine CYCLES CPU, 16 sample —
  BERHASIL ~3,3 detik, output `render-test/frame_0001.png` (PNG 320x240
  RGBA, 65.824 byte, terverifikasi valid via `file` + PIL).
- **Catatan:** render EEVEE headless GAGAL di VM ini karena lib sistem
  hilang (`Couldn't open libEGL.so.1`) — EEVEE butuh EGL/Vulkan; pakai
  Cycles CPU untuk render headless di VM ini. Render Cycles CPU jalan
  normal tanpa GPU.
- **Total ukuran folder 07-blender/ setelah instalasi:** 1,7 GB
  (termasuk tarball 389 MB + hasil ekstrak 1,3 GB).

## Deskripsi

Blender adalah software 3D gratis dan open source yang mencakup seluruh
pipeline 3D: modeling, rigging, animation, simulasi, rendering, compositing,
motion tracking, dan video editing. Dipakai untuk rigging karakter dan
animasi karakter 3D.

## Kenapa tidak di-clone

Repo sumber Blender sangat besar (source C++ lengkap, di atas 1 GB) dan
meng-clone-nya tidak diperlukan untuk memakai Blender. Yang disimpan di sini
hanya README upstream sebagai dokumentasi.

## Cek di VM (23 Nov 2026)

- `which blender` → tidak ditemukan (`command not found`).
- `blender --version` → tidak bisa dijalankan, binary tidak ada.
- Node.js v24.22.1 dan npm 10.9.4 tersedia di VM (bukan kebutuhan Blender).

## Cara pakai (ringkas)

1. Instal Blender dari situs resmi (blender.org) — unduh binary sesuai OS,
   bukan dari repo sumber.
2. Buka Blender, buat/import model karakter, buat armature (rig) untuk
   tulang, kaitkan mesh ke rig (skinning/weight paint), lalu buat animasi
   dengan keyframe di Timeline/Dope Sheet/Graph Editor.
3. Render hasil animasi dari dalam Blender (Eevee/Cycles) atau ekspor ke
   format lain (mis. glTF/FBX) untuk dipakai di web/game engine.
4. Dokumentasi resmi: https://docs.blender.org/manual/en/latest/

## File utama (tersimpan lokal)

- `README-upstream.md` — README resmi repo Blender (deskripsi, tautan
  proyek, lisensi GPL v3). Hanya itu; tidak ada file source Blender di sini.

## Yang masih butuh

- (Selesai 23 Nov 2026 — Blender 5.3.0 terinstal & terverifikasi, lihat
  "Verifikasi 23 Nov 2026" di atas.)
- Uji rig + animasi karakter sederhana bila diminta.
- Tidak butuh API key.
