# Muse API (useapi.net) — SKILL

> **PERINGATAN — BACA DULU SEBELUM PAKAI.** Repo ini adalah contoh kode untuk
> **API pihak ketiga useapi.net — BUKAN API resmi Meta.** Skill aslinya ada di
> `skills/muse-video/SKILL.md` (128 baris); file ini hanya ringkasan + peringatan lokal.

## Apa ini

REST API + MCP server + contoh Node.js/Python + workflow n8n untuk memakai Muse
(muse.ai) dari baris perintah: gambar, video 10 detik bersuara + dialog, gabung
maks. 9 foto jadi 1 gambar, restorasi foto lama, foto berbicara, ganti orang di video.
Setiap file hasil punya `assetId` yang bisa langsung jadi input job berikutnya
(tanpa unduh–unggah ulang). Semua video ±10 detik, ±720p, tanpa parameter aspek/
durasi/resolusi — semua ditulis di dalam prompt (mis. `in exactly 16:9 aspect ratio`).

## Biaya (per Oktober 2026, dari README repo)

- **useapi.net: $15/bulan** (semua API, mencakup 3 akun Muse). Inilah biaya wajibnya.
- **Langganan Muse:** Free / Power $20/bln / Maximum $100/bln. Paket **gratis bisa** —
  video memakai 2–3% kuota mingguan, gambar 0–1% (tes mereka 12 Okt 2026).
- Meta TIDAK menjual API video Muse resmi di harga berapa pun (Model API resmi
  hanya punya Muse Image $0,01/gambar, tanpa model video dan tanpa API agen Muse).

## Risiko privasi & keamanan — WAJIB dipahami pengguna

1. **Akun Muse diserahkan ke pihak ketiga:** setup mengharuskan memasukkan
   **email + password akun muse.ai** ke useapi.net ("Setup Muse"), dan useapi.net
   menyimpan sesi login itu tetap aktif di server mereka.
2. **Materi diunggah ke server pihak ketiga:** foto/video (maks. 50 MB per file)
   dikirim ke `api.useapi.net` lalu diteruskan ke Muse — bukan langsung ke Meta.
   Foto karakter / materi pribadi berarti melewati server useapi.net.
3. **Batasan akun:** akun Muse harus dibuat di AS, Kanada, Jepang, atau Singapura
   (wilayah Muse tersedia per Okt 2026); setelah ditambahkan, API bisa dipanggil
   dari mana saja.
4. **Tidak ada jaminan resmi:** useapi.net menyatakan sendiri "independent third-party
   API, not affiliated with or endorsed by Meta" — kalau Meta mengubah/memblokir
   akses, layanan bisa mati sewaktu-waktu; akun Muse juga berisiko dibatasi karena
   dipakai lewat jalur tidak resmi.

## Cara pakai (HANYA setelah pengguna setuju eksplisit)

```bash
# 1. Daftar useapi.net + dapatkan API token ($15/bln) — JANGAN dilakukan tanpa izin pengguna
# 2. Tambahkan akun Muse lewat Setup Muse (email + password) — JANGAN tanpa izin pengguna
export USEAPI_TOKEN=user:12345-...
cd images-videos
node ./images-videos.mjs <API_TOKEN> <EMAIL>          # atau: python3 ./images-videos.py <API_TOKEN> <EMAIL>
node ./images-videos.mjs <API_TOKEN> <EMAIL> --steps portrait-video   # hanya 1 gambar + 1 video
# Short bernarasi 30 detik (3 scene 9:16 + gabung ffmpeg):
cd ../narrated-short && node ./narrated-short.mjs <API_TOKEN> <EMAIL>
```

Skill agent (Claude Code/Codex): `npx skills add useapi/muse-api --skill muse-video`.
MCP server (hosted, 37 tools): `https://api.useapi.net/v1/muse/mcp`, header
`Authorization: Bearer <USEAPI_TOKEN>`. Jangan pernah mencetak token, menampilkannya
di log, atau menulisnya ke file.

## Status lokal (23 Nov 2026)

- **DOKUMENTASI SAJA — BLOKIR pemakaian nyata.** Tidak ada pendaftaran, tidak ada
  token, tidak ada kredensial yang dimasukkan. Yang sudah diverifikasi tanpa kredensial:
  `python3 -m py_compile` lolos untuk kedua script Python; `node --check` lolos untuk
  kedua script Node.js; script tanpa argumen menampilkan usage dengan sopan dan berhenti
  sebelum menyentuh jaringan (`node images-videos.mjs` → `Usage: ...`, exit 0).
- Contoh paling relevan untuk pengguna: `narrated-short/` (Short 30 detik bernarasi,
  3 scene 9:16 digabung ffmpeg — pola yang sama dengan video TikTok Mra News) dan
  `images-videos/` (ganti orang di video — relevan dengan konsistensi wajah, tapi
  lewat jalur pihak ketiga).
- Butuh persetujuan eksplisit pengguna sebelum: (a) daftar useapi.net / bayar $15/bln,
  (b) memasukkan email+password akun Muse, (c) mengunggah foto karakter ke API ini.

## CATATAN karakter — untuk pengguna (23 Nov 2026)

Jangan pakai repo ini dulu sebelum tiga hal di atas disetujui. Kalau pengguna mau
coba jalur resmi/lebih aman: video karakter dan TikTok Mra News bisa dirancang dengan
skill 1–3 di batch ini (gratis, lokal, tanpa kredensial), dan generate-nya menunggu
Muse Video bawaan dibuka blokir region-nya — atau lewat model video lain yang sudah
dikenal (Seedance dkk.) yang tidak meminta password akun.
