# demucs

## Apa ini

Demucs adalah model **music source separation** (pemisahan sumber suara musik)
dari Meta (Facebook Research) — memisahkan satu file lagu campuran menjadi
stem terpisah: **drums, bass, vocals, dan other** (iringan lain). Versi v4
memakai Hybrid Transformer Demucs (HTDemucs) dan mencapai SDR 9,00 dB pada
MUSDB HQ; ada juga model eksperimental 6 stem yang menambah **guitar** dan
**piano**.

Dibuat oleh Alexandre Défossez dkk. (paper Hybrid Demucs / HTDemucs).

> **PENTING:** Repo facebookresearch/demucs ini **sudah tidak di-maintain lagi**
> oleh penulisnya (dia sudah keluar dari Meta). Fork aktifnya ada di
> https://github.com/adefossez/demucs — untuk pemakaian jangka panjang,
> pertimbangkan fork itu. Repo ini tetap berfungsi penuh.

## Kapan dipakai

- Mengambil **vokal saja** dari sebuah lagu untuk dipakai sebagai backsound /
  acapella di konten, atau sebaliknya mengambil **instrumental saja** (mode
  karaoke) supaya tidak bentrok dengan voice-over.
- Membersihkan audio klip yang ada musik latarnya: pisahkan vokal → proses
  vokal (DeepFilterNet) → campur ulang.
- Membuat remix / mashup / konten reaksi musik.
- Dalam pipeline pengguna: tahap opsional setelah VOD diunduh, kalau klip
  mengandung musik yang perlu dipisah dari suara pembicara.

## Cara pakai minimal

```bash
pip install -U demucs
demucs lagu.mp3
# hasil: separated/htdemucs/lagu/drums.wav, bass.wav, vocals.wav, other.wav

# Hanya vokal (mode karaoke / instrumental):
demucs --two-stems=vocals lagu.mp3

# Output MP3, bukan WAV:
demucs --mp3 --mp3-bitrate 192 lagu.mp3

# Model lain (v3 klasik, mdx, atau 6 stem):
demucs -n htdemucs_ft lagu.mp3        # model v4 fine-tuned (default)
demucs -n htdemucs_6s lagu.mp3       # 6 stem: + gitar & piano
demucs -n mdx_extra lagu.mp3         # model MDX

# Beberapa file sekaligus, paralel 2 job:
demucs -j 2 lagu1.mp3 lagu2.mp3
```

Model diunduh otomatis dari internet saat pertama kali dipakai (bukan dari
repo ini). Butuh PyTorch; jalan di CPU (lambat) atau GPU CUDA (cepat).

## Catatan buat pengguna

- **Jangan pakai demucs untuk membersihkan noise** — itu tugas DeepFilterNet.
  Demucs khusus memisahkan instrumen/vokal musik.
- Untuk konten Reels/TikTok: `demucs --two-stems=vocals` paling sering dipakai —
  dapat instrumental bersih untuk backsound tanpa vokal penyanyi aslinya.
- Perhatikan hak cipta: stem hasil pisahan tetap lagu orang lain; untuk
  backsound aman, tetap pakai musik royalty-free atau lagu yang memang boleh
  dipakai (seperti yang sudah dilakukan untuk film Motionite).
- Kualitas vokal hasil pisahan tidak 100% bersih — masih ada sisa bleed
  instrumen. Kalau mau dipakai sebagai voice-over, lanjutkan dengan
  DeepFilterNet.
- Model 6 stem: gitar lumayan, piano masih banyak artefak (menurut README).
- Belum di-install/di-test di VM ini — perintah di atas dari README upstream.

## Sumber

- Repo: https://github.com/facebookresearch/demucs
- Fork aktif: https://github.com/adefossez/demucs
- Paper: https://arxiv.org/abs/2211.12185 (Hybrid Transformer Demucs)
- Demo: https://huggingface.co/spaces/akhaliq/demucs

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — demucs 4.1.0 (pip, venv utama). Model htdemucs otomatis terunduh, `python -m demucs --mp3 -o out ucapan.wav` selesai ~17 detik (CPU), 4 stem MP3 dihasilkan: drums/bass/other/vocals (`test-media/demucs-out/htdemucs/ucapan/`).
