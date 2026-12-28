# react-three-rapier

- **Nama:** @react-three/rapier (react-three-rapier)
- **Sumber:** https://github.com/pmndrs/react-three-rapier
- **Dokumen API:** https://pmndrs.github.io/react-three-rapier
- **Lisensi:** MIT
- **Status verifikasi:** DOKUMENTASI SAJA — clone & uji npm DIBLOKIR
  (lihat "Catatan keamanan" di bawah). Repo belum ada di folder ini.

## Deskripsi

Wrapper React untuk Rapier, mesin fisika berbasis WASM, yang dirancang
menyatu dengan pipeline react-three-fiber. Tujuannya: mesin fisika cepat
dengan API kecil dan sederhana. Dipakai untuk fisika nyata di scene 3D
React: gravitasi, tabrakan, gaya, sendi (joint), dan sensor.

Komponen inti: `<Physics>` (dunia fisika, wajib di dalam `<Suspense>`),
`<RigidBody>` (benda yang masuk simulasi; collider otomatis dari bentuk
mesh: cuboid, ball, trimesh, hull, atau dimatikan), komponen Collider
(buatan tangan, mis. BallCollider/CuboidCollider), `<InstancedRigidBodies>`
untuk ribuan instance, serta prop `debug` untuk melihat collider secara live.

## Versi — penting

- **v2** mendukung @react-three/fiber v9 dan React v19.
- **v1** untuk React v18 + @react-three/fiber v8.
- Jangan campur versi: cek versi React/fiber di proyek dulu sebelum pasang.

## Cara pakai (ringkas)

Pasang paket `@react-three/rapier` dari npm ke proyek React + react-three-
fiber. Di dalam `<Canvas>`, bungkus objek 3D dengan `<Physics>` lalu
`<RigidBody>` (atur mis. restitution/bounce dan jenis collider), tambah
lantai/dinding sebagai collider, dan atur gravitasi lewat prop Physics bila
perlu. Untuk debug, aktifkan prop `debug` pada `<Physics>`.

## File utama (tersimpan lokal)

- **Belum ada.** Folder `09-react-three-rapier/` masih kosong: clone
  `--depth 1` tidak sempat berjalan karena proses batch dihentikan.

## Catatan keamanan (penting)

Proses batch dihentikan karena hasil eksekusi terkait batch ini gagal
pemeriksaan keamanan eksekusi (execution-risk check). Sesuai aturan keamanan,
tidak dilakukan clone, instal npm, maupun test di VM ini untuk repo ini.
Verifikasi nyata masih tertunda.

## Yang masih butuh

- **Persetujuan eksplisit pengguna** untuk mengulang clone `--depth 1` dan
  uji npm (pasang bersama three/react di folder test kecil, atau minimal
  cek info paket) setelah peninjauan.
- Dependensi: React, @react-three/fiber (versi harus cocok, lihat di atas),
  three. Proyek React full tidak dibuat — sengaja, karena berat.
- Tidak butuh API key.

## Verifikasi 23 Nov 2026

- **Clone upstream: TERINSTAL & TERVERIFIKASI.** `git clone --depth 1 https://github.com/pmndrs/react-three-rapier 09-react-three-rapier/upstream` → selesai, **2,0 MB**. Isi: `packages/react-three-rapier`, `packages/react-three-rapier-addons`, `demo/`. Versi upstream: **@react-three/rapier 2.2.0**, @react-three/rapier-addons 5.0.0. Commit `ae5c3fe` ("Merge pull request #775 from pmndrs/changeset-release/main"). SKILL.md dipertahankan, clone di subfolder `upstream/`.
- **Paket npm: TERINSTAL & TERVERIFIKASI.** Proyek uji `test-react/` (React 19): `npm install react@19 react-dom@19 three @react-three/fiber @react-three/rapier @react-three/postprocessing` → **@react-three/rapier@2.2.0**, @react-three/fiber@9.8.2, react@19.3.1, react-dom@19.3.1, three@0.187.0. Dipakai stack **React 19 + fiber v9 + rapier v2** (sesuai aturan versi: v2 untuk fiber v9/React 19; v1 hanya untuk React 18/fiber v8 — tidak dipakai). Test `node test.mjs`: `Physics: function`, `RigidBody: object`, `CuboidCollider: object`, exit 0. (Satu warning deprecation `THREE_CJS_DEPRECATED` dari dependensi internal, bukan error.)
- Status lama "DOKUMENTASI SAJA — clone & uji npm DIBLOKIR" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
