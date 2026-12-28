# react-postprocessing

- **Nama:** @react-three/postprocessing (react-postprocessing)
- **Sumber:** https://github.com/pmndrs/react-postprocessing
- **Dokumen:** https://docs.pmnd.rs/react-postprocessing
- **Lisensi:** MIT
- **Status verifikasi:** DOKUMENTASI SAJA — clone & uji npm DIBLOKIR
  (lihat "Catatan keamanan" di bawah). Repo belum ada di folder ini.

## Deskripsi

Wrapper `postprocessing` untuk @react-three/fiber. Memberi rantai efek
sinematik pada scene 3D React tanpa ratusan baris kode: Bloom, Depth of
Field (DOF/bokeh), Noise, Vignette, dan efek lainnya. Efek digabung lewat
satu EffectPass (hemat render pass, tiap efek bisa pilih blend function
sendiri), plus gamma correction dan WebGL2 MSAA sebagai default sehingga
hasil tajam tanpa tepi bergerigi.

## Cara pakai (ringkas)

Pasang paket `@react-three/postprocessing` dari npm ke proyek React +
react-three-fiber. Di dalam `<Canvas>`, letakkan `<EffectComposer>` dan isi
dengan efek yang diinginkan — contoh kombinasi umum: DepthOfField, Bloom,
Noise, dan Vignette. Atur parameter tiap efek (mis. ambang luminansi Bloom,
jarak fokus DOF) sesuai tampilan yang diinginkan. Demo interaktif lengkap
dengan kode ada di situs pmndrs.

## File utama (tersimpan lokal)

- **Belum ada.** Folder `10-react-postprocessing/` masih kosong: clone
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
- Dependensi: React, @react-three/fiber, three, dan library `postprocessing`.
  Proyek React full tidak dibuat — sengaja, karena berat.
- Tidak butuh API key.

## Verifikasi 23 Nov 2026

- **Clone upstream: TERINSTAL & TERVERIFIKASI.** `git clone --depth 1 https://github.com/pmndrs/react-postprocessing 10-react-postprocessing/upstream` → selesai, **1,9 MB**. Isi: `src/` (EffectComposer.tsx, effects/, passes/), `docs/`. Versi upstream: **@react-three/postprocessing 3.2.2**. Commit `e07ef9a` ("chore: bump version to 3.2.2"). SKILL.md dipertahankan, clone di subfolder `upstream/`.
- **Paket npm: TERINSTAL & TERVERIFIKASI.** Proyek uji `test-react/` (React 19, sama dengan 09): `npm install ... @react-three/postprocessing` → **@react-three/postprocessing@3.2.2**, @react-three/fiber@9.8.2, react@19.3.1, three@0.187.0. Test `node test.mjs`: `EffectComposer: object`, `Bloom: function`, `DepthOfField: function`, `Noise: function`, `Vignette: function`, exit 0.
- Status lama "DOKUMENTASI SAJA — clone & uji npm DIBLOKIR" sudah tidak berlaku: persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB.
