# 6 Tools AI Gratis GitHub

Skill terpisah, dipelajari 24 Des 2026 dari Reel Facebook Muzakki (@dhaifullah.zakki),
judul di layar "6 TOOLS AI GRATIS · GITHUB", reel 1659889908328908, sekitar 52-55 detik.
Isi: enam tools open source di GitHub buat ngonten, diungkap satu per satu.

## Enam tools-nya

1. **AutoClip** (zhouxiaoka/autoclip)
   Video panjang (podcast/live) jadi klip pendek siap upload.

2. **video-use** (browser-use/video-use)
   Skill Claude buat edit video. Salah ngomong dan bagian kosong terpotong otomatis.
   Syarat jujur: perlu API key transkripsi.

3. **MoneyPrinterTurbo** (harry0703/MoneyPrinterTurbo)
   Kreator faceless. Ketik topik, AI buat naskah, voiceover, footage, subtitle.
   Syarat jujur: perlu API key model bahasa.

4. **OmniVoice + LatentSync** (k2-fsa, bytedance)
   Clone suara sendiri, terjemahkan ke bahasa lain, gerak bibir menyesuaikan.

5. **RobustVideoMatting** (PeterL1n/RobustVideoMatting)
   Hapus background video gratis, unlimited, jalan lokal.

6. **Wan2.2** (Wan-Video/Wan2.2)
   Generate video gratis tanpa langganan, syarat GPU kuat (layar menyebut 24GB ke atas).
   VM kita CPU saja, jadi Wan lokal tidak praktis. Jalur kita tetap cloud gratis.

## Workflow ngonten-nya

1. Video panjang dipotong jadi klip pendek pakai AutoClip.
2. Hasil edit dibersihkan, salah ucap dan jeda kosong dipotong video-use.
3. Tidak mau tampil: topik masuk MoneyPrinterTurbo, keluar naskah, voiceover, footage, subtitle.
4. Versi multibahasa: clone suara OmniVoice, terjemahkan, sinkronkan bibir LatentSync.
5. Background dihapus atau diganti lokal pakai RobustVideoMatting.
6. B-roll generatif dari prompt teks pakai Wan2.2, kalau GPU tersedia.

## Format konten listicle-nya (kenapa reel ini jalan)

- Hook 2 detik: perintah screenshot biar tidak lupa, angka spesifik, kata gratis, janji manfaat.
- Daftar awal sebagian ter-blur, diungkap satu per satu, rasa penasaran dijaga.
- Tiap tool dijual satu manfaat konkret plus contoh visual, bukan fitur teknis.
- Syarat tersembunyi ditampilkan jujur (API key, GPU), itu yang bikin percaya.
- Penutup: rekap daftar lengkap buat screenshot, CTA satu kata di komentar buat DM.
- Visual: motion graphics gaya terminal, latar grid terang, kartu repo, label Rp0,
  avatar kreator, transisi wipe dan blur reveal, indikator progres.
- Audio: voiceover Indonesia cepat energik, tanpa musik latar menonjol.

## Status install di VM (24 Dec 2026, izin eksplisit pengguna "Instal Smua")

Semua terinstall di VM (bukan HP), gratis, tanpa API key dimasukkan.
Model multi-GB tidak didownload. Detail + bukti verifikasi di subfolder.

| # | Tool | Status | Ukuran folder | Catatan |
|---|------|--------|---------------|---------|
| 1 | AutoClip 1.8.2 | installed + verified | 1,3 GB | Whisper base 142 MB ada; LLM key kosong, jalur zero-key |
| 2 | video-use 0.1.0 | installed + verified | 603 MB | helper --help jalan; transkripsi perlu key ElevenLabs |
| 3 | MoneyPrinterTurbo 1.3.13 | installed + verified | 1,6 GB | cli.py --help jalan; generate perlu provider |
| 4a | OmniVoice 0.2.1 | code+deps, model pending | 1,9 GB | omnivoice-infer --help jalan; model ~3,27 GB belum download |
| 4b | LatentSync | code+deps, checkpoint pending | 3,1 GB | inference.py --help jalan; checkpoint ~5,15 GB, VRAM 18 GB |
| 5 | RobustVideoMatting | installed + verified ONNX CPU | 205 MB | model 15 MB, smoke test 3 frame jalan |
| 6 | Wan2.2 | code+deps CPU, model pending | 1,7 GB | generate.py gagal CUDA di VM CPU; model 34,2 GB+, cloud gratis |

## Aturan pakai di sini

- Izin install keenamnya sudah diberikan pengguna 24 Dec 2026 ("Instal Smua").
  Tool baru di luar daftar ini tetap cek sumber/risiko dulu.
- Gratis berarti Rp0. API key transkripsi atau model bahasa hanya dari jalur gratis
  yang sudah ada, tidak daftar berbayar, tidak top up.
- Wan2.2 lokal jangan dijanjikan di VM CPU. Pakai jalur cloud gratis yang sudah terbukti.
- Janji penghasilan di hook aslinya tidak dipakai ulang sebagai janji kita.
