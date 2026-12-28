---
name: prompt-video-realistis
description: Koleksi prompt video AI realistis (Muse Video) untuk konten — selfie vlog, boyfriend POV, fashion close-up, transisi outfit, cinematic, dance, dokumenter. Pakai saat menulis/mengadaptasi prompt video realistis, storyboard per detik, atau konsistensi wajah/outfit dari reference sheet.
---

# Prompt Video Realistis

Koleksi prompt video AI realistis yang sudah teruji di Muse Video, diambil 28 Des 2026 dari dua repo publik. Isi prompt terbaca dan terverifikasi dari file JSON kedua repo.

## Sumber dan lisensi

1. `source/awesome-muse-prompts/` — https://github.com/museaigen/awesome-muse-prompts
   - Lisensi MIT, commit `cbd4c448810a842ac4a53b82ef4d82ea5e1816de`.
   - 132 prompt (120 video, 12 gambar) dalam 9 topik, data di `data/prompts.json`, halaman topik di `topics/`, thumbnail di `assets/`.
   - Topik: fashion close-up (14), selfie vlog (44), boyfriend POV (18), retro 80/90an (14), transisi dan ganti outfit (5), cinematic story dan drama (8), dance (3), dokumenter dan landscape (5), estetika Tiongkok kuno (2), plus contoh standalone (19).
   - Catatan: repo ini mempromosikan situs dan sponsor pihak ketiga termasuk jual akun dan API berbayar. Abaikan promosi itu, pakai promptnya saja, jangan daftar atau bayar tanpa keputusan pemilik.
2. `source/muse-video-prompts/` — https://github.com/apimodels/muse-video-prompts
   - Lisensi Creative Commons Attribution 4.0 (CC-BY-4.0): pakai dan adaptasi boleh, wajib atribusi ke kreator asli yang tercantum di tiap file prompt.
   - Commit `50529619391dc575fecd7ea5e4263ee179c703dc`.
   - 205 prompt dari 68 kreator, satu file per prompt di `prompts/` (MV001 sampai MV205), data gabungan di `data/prompts.json`, halaman pencarian `index.html`.
   - Kategori terbesar: boyfriend POV (39), multi-shot beat cut reference-sheet (31), selfie dan vlog (28), periode Tiongkok (23), dance (14), fantasi/animasi/CG (14), fashion portrait (12).
   - Catatan: `starter/muse_video_quickstart.py` adalah contoh klien API berbayar pihak ketiga yang butuh API key. Jangan dijalankan, jangan isi key, tanpa keputusan dan anggaran pemilik.

Total 337 prompt dari kedua repo, sebagian tumpang tindih tema dan contoh.

## Pola prompt yang dipakai

- **Reference-sheet template** (paling banyak ditiru): satu gambar referensi gabungan, headshot di kiri dan three-view outfit di kanan. Prompt lalu mengunci urutan: karakter, properti, scene, cahaya, kamera, storyboard per shot dengan langkah 0,3 detik, gaya, audio, parameter, negative prompt. Cut ditaruh di beat musik. Wajah dan outfit wajib sama di semua shot.
- **Boyfriend POV**: kamera adalah mata pacar, vertikal 9:16, satu take 10 detik, pacar tidak masuk frame kecuali tangan/lengan, aksi ditulis 0–2 / 2–5 / 5–8 / 8–10 detik dengan satu baris dialog.
- **Phone realism**: selfie/vlog/POV sengaja minta cacat kamera HP — handheld shake, focus breathing, kompresi platform, 720p, larangan HDR dan retouch studio — supaya terasa rekaman asli, bukan iklan.
- **Format lock, Master, Clip**: prompt panjang Inggris membuka dengan kunci format (rasio dan resolusi), blok Master yang mengunci karakter dan kostum kata per kata dan diulang di tiap clip, lalu shot per clip dengan daftar Avoid. Dance menambah tempo lock BPM dan timestamp downbeat.
- **Kontinuitas seri**: karakter dikunci reference image dan paragraf yang tidak berubah, yang diganti hanya plot atau lokasi per episode.

## Cara pakai untuk konten

1. Pilih kategori yang cocok, baca 2–3 prompt contoh dari `data/prompts.json` atau file `prompts/MVxxx`.
2. Adaptasi, jangan salin mentah untuk publik: ganti karakter, outfit, lokasi, dan dialog sesuai konten sendiri. Untuk prompt CC-BY yang dipakai dekat dengan aslinya, cantumkan atribusi kreator.
3. Kunci konsistensi wajah/outfit dengan reference sheet, tulis storyboard per detik, sebut parameter (durasi, rasio, fps) dan negative prompt (face swap, distorsi wajah, jari ekstra, watermark, flicker).
4. Untuk hasil realistis HP: minta handheld, cahaya natural, dan cacat kamera ringan; hindari kata cinematic berlebihan pada format vlog.
5. Periksa hasil frame per frame sebelum dinyatakan jadi: wajah sama, outfit sama, tangan normal, teks tidak overflow.

## Keamanan

- Kedua repo isinya teks prompt, JSON, gambar, dan markdown. Tidak ada script install, tidak ada curl pipe bash. Satu-satunya kode adalah contoh API berbayar di atas dan halaman pencarian statis, keduanya tidak dijalankan saat install 28 Des 2026.
- Jangan masukkan API key, jangan daftar layanan sponsor, dan jangan beli akun dari tautan promosi di repo.
