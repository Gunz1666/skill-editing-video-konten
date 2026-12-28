# Openverse API — Skill

> Sumber: https://api.openverse.org/v1/ (API publik WordPress/Openverse, kode di https://github.com/WordPress/openverse)
> Lisensi API/dokumentasi: MIT (kode Openverse). **Hasil pencarian berlisensi Creative Commons** — tiap item membawa lisensi sendiri (CC BY, BY-SA, BY-NC, BY-NC-SA, BY-ND, BY-NC-ND, CC0, PDM); wajib cek kolom `license` + `attribution` per item.
> Status: **TERVERIFIKASI (API live, tanpa key)** — 2026-11-23, curl nyata dari VM.

## Apa fungsinya

Openverse adalah mesin pencari konten berlisensi terbuka (gambar + audio/SFX/musik) dari Flickr, Jamendo, Wikimedia, dll. Dipakai untuk cari **SFX dan musik gratis** buat video/motion tanpa API key — cocok untuk Mra News / konten TikTok pengguna.

## Cara pakai (tanpa key)

```bash
# Cari gambar
curl "https://api.openverse.org/v1/images/?q=cat&page_size=5"

# Cari audio / SFX / musik
curl "https://api.openverse.org/v1/audio/?q=rain&page_size=5"
curl "https://api.openverse.org/v1/audio/?q=music&license=by&page_size=5"

# Filter lisensi komersial saja (boleh dipakai komersial)
curl "https://api.openverse.org/v1/audio/?q=applause&license_type=commercial&page_size=5"

# Detail satu item
curl "https://api.openverse.org/v1/audio/<id>/"
```

Parameter berguna: `q`, `page_size` (maks 500, default 20), `license` (`by`, `by-sa`, `by-nc`, `by-nc-sa`, `by-nd`, `by-nc-nd`, `cc0`, `pdm`), `license_type` (`commercial`, `modification`), `category` (audio: `music`, `sound_effects`, `podcast`...), `duration`, `filter_dead` (skip link mati).

## Rate limit (tanpa key, header respons 2026-11-23)

- Anonim: **20 request/menit (burst), 200 request/hari (sustained)** — header `x-ratelimit-limit-anon_burst: 20/min`, `x-ratelimit-limit-anon_sustained: 200/day`.
- Dengan key gratis (daftar di https://api.openverse.org/v1/register/): 100/menit, 5.000/hari. Key dikirim sebagai header `Authorization: Bearer <token>`.
- Untuk pemakaian berat (cron Mra News 2x/hari) daftar key gratis — tetap Rp0.

## Aturan lisensi — PENTING

- **Selalu tampilkan atribusi** dari kolom `attribution` (nama kreator + lisensi + link). Contoh: `"Cat Fish 2" by admiller is licensed under CC BY 2.0.`
- `by-nc*` = **dilarang komersial** (jangan dipakai untuk konten monetisasi/iklan).
- `*-nd` = dilarang modifikasi (jangan dipotong/remix).
- Paling aman untuk konten monetisasi: filter `license_type=commercial` + `license=by` atau `cc0`.

## Verifikasi nyata (2026-11-23)

```bash
curl "https://api.openverse.org/v1/images/?q=cat&page_size=2"
# -> HTTP 200, result_count: 240. Item 1: "Cat Fish 2" by admiller, CC BY 2.0, Flickr.

curl "https://api.openverse.org/v1/audio/?q=music&page_size=2"
# -> HTTP 200, result_count: 240. Item 1: "Private Music (Cafe Mix)" by Ensono,
#    CC BY-NC-ND 3.0, Jamendo, durasi 281 detik, genre electronic/house.
```

File contoh respons lengkap tersimpan di folder ini: `contoh-images-cat.json`, `contoh-audio-music.json`.

## Masih butuh

- Tidak butuh apa-apa untuk pemakaian dasar. Opsional: daftar API key gratis kalau pemakaian >200 request/hari.
