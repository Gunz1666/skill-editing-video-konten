# Wan2.2

Generate video dari teks/gambar (juga speech-to-video dan animate).
Dicek 24 Des 2026. Kode dan bobot gratis Rp0 tanpa API key, tetapi
**lokal di VM ini tidak praktis**: VM CPU-only, RAM 7,8 GB, tanpa GPU.
Jalur kita: cloud gratis. Jangan janjikan Wan lokal di VM ini.

## Status

**Code-only. Belum terinstall, belum pernah dijalankan, tidak ada bobot
yang diunduh.** Repo di-clone dangkal (`--depth 1`) untuk dibaca saja.
Tidak ada dependency yang diinstall dan tidak ada kode repo yang
diimpor/dijalankan (hasil clone ditandai risiko eksekusi oleh sistem,
jadi berhenti di baca teks; lanjut menjalankan perlu izin eksplisit,
dan tetap butuh GPU di luar VM ini).

- Sumber: https://github.com/Wan-Video/Wan2.2 (repo resmi Wan, Alibaba)
- Lisensi: **Apache-2.0** untuk kode dan model menurut README/LICENSE.txt.
  Pemakaian komersial diizinkan; upstream tidak mengklaim hak atas output.
- Commit ter-clone: `1ea34ff48f87168174e12956e200b1d908b1c5ff`
  (2026-09-21, branch `main`)
- Path: `~/workspace/custom-skills/6-tools-ai-gratis-github/wan2-2/Wan2.2`
- Ukuran clone di disk: 18 MB (termasuk contoh media). Ukuran repo
  menurut GitHub API: 8.346 KB. Bobot model tidak termasuk, lihat tabel.

## Cek sumber/keamanan (24 Des 2026, GitHub API + baca teks)

- Repo ada, tidak diarsipkan, aktif. 20.666 stars, 2.962 forks,
  396 open issues. Push terakhir 2026-09-21. Dibuat 2025-07-28.
- `pyproject.toml`: build setuptools standar, paket `wan`, tanpa hook
  build kustom yang terlihat. `Makefile` hanya target format kode.
- `requirements.txt`: torch>=2.4.0, torchvision, torchaudio,
  opencv-python, diffusers, transformers (dibatasi <=4.51.3), tokenizers,
  accelerate, imageio[ffmpeg], easydict, ftfy, dashscope, flash_attn,
  numpy<2. `flash_attn` butuh GPU CUDA dan build berat; di CPU VM ini
  jalur install resmi memang bukan untuk kita.
- `requirements_animate.txt` menarik SAM-2 langsung dari git GitHub
  (commit terpin) plus decord/peft/onnxruntime/pandas. Perlakukan sebagai
  risiko tambahan; jangan install tanpa cek ulang.
- `requirements_s2v.txt` jauh lebih gemuk (openai-whisper, gdown, wget,
  librosa, modelscope, GitPython, dll). Tidak diinstall.
- Prompt extension opsional memakai DashScope API key. Kita tidak pakai:
  tanpa API key, tanpa daftar berbayar. Mode tanpa prompt extension
  adalah mode dasar resmi.
- Ini bukan audit penuh seluruh kode. Yang diperiksa: metadata API,
  README, INSTALL.md, pyproject.toml, Makefile, ketiga requirements,
  daftar file root.

## Model, ukuran persis, dan VRAM (metadata Hugging Face Wan-AI, 24 Des 2026)

Total byte di bawah adalah jumlah semua file di repo model HF saat dicek.
Tidak ada yang diunduh. Lisensi kartu model semuanya apache-2.0.

| Model | Fungsi | Total unduhan | VRAM menurut README resmi |
|---|---|---|---|
| Wan2.2-TI2V-5B | Teks+gambar ke video 720p 24fps | 34.203.123.497 byte (~34,2 GB) | minimal 24 GB (mis. RTX 4090), dengan offload |
| Wan2.2-T2V-A14B | Teks ke video 480p/720p, MoE 27B total/14B aktif | 126.201.624.837 byte (~126,2 GB) | minimal 80 GB satu GPU, dengan offload |
| Wan2.2-I2V-A14B | Gambar ke video 480p/720p, MoE 27B/14B | 126.205.359.703 byte (~126,2 GB) | minimal 80 GB satu GPU, dengan offload |
| Wan2.2-S2V-14B | Audio+ gambar ke video | 49.148.820.007 byte (~49,1 GB) | minimal 80 GB satu GPU |
| Wan2.2-Animate-14B | Animasi/replacement karakter dari video | 72.376.533.926 byte (~72,4 GB) | tidak disebut; contoh resmi 1 GPU dan 8 GPU |

Catatan ukuran: TI2V-5B saja sudah ~34,2 GB (diffusion ~20 GB, text
encoder UMT5 ~11,4 GB, VAE ~2,8 GB). A14B ~126 GB per model, melebihi
disk bebas VM (~78 GB) bahkan sebelum VRAM dibahas. RAM sistem yang
dibutuhkan tidak dinyatakan upstream; offload memindahkan beban ke RAM,
jadi RAM 7,8 GB VM ini juga jauh dari cukup.

## Cara pakai yang realistis untuk kita

1. **Cloud gratis (jalur utama).** README resmi menunjuk demo hosted:
   Hugging Face Space Wan-2.2-5B (TI2V-5B), HF Space/ModelScope Studio
   untuk S2V dan Animate, dan wan.video. Kuota, antrean, resolusi, dan
   watermark jalur gratis berubah-ubah dan tidak dijamin upstream;
   cek kondisi saat mau pakai, jangan top up/berlangganan tanpa perintah.
2. **GPU orang lain yang sudah kita punya akses gratisnya** (mis. Colab
   gratis) hanya kalau kuota GPU-nya benar-benar cukup untuk TI2V-5B
   terkuantisasi/offload; angka resmi tetap 24 GB VRAM, jadi anggap
   eksperimen, bukan janji hasil.
3. **Lokal hanya di mesin GPU sungguhan** (bukan VM ini): clone repo,
   install `requirements.txt` di venv, unduh satu model dari HF/ModelScope
   ke folder checkpoint, lalu jalankan `generate.py` dengan `--task`
   (`t2v-A14B`, `i2v-A14B`, `ti2v-5B`, `s2v-14B`, `animate-14B`),
   `--size`, `--ckpt_dir`, `--prompt`, dan flag offload sesuai README.
   Ukuran 720p TI2V-5B adalah `1280*704` (bukan 1280*720).
   Detail perintah persis ada di README repo; jangan pakai prompt
   extension DashScope (butuh API key).

## Batas jujur

- Tidak ada bukti jalan dari VM ini: tidak ada install, impor, run,
  atau unduhan bobot. Verifikasi hanya metadata GitHub/HF API, clone
  dangkal, dan baca README/INSTALL/pyproject/requirements/daftar file.
- "Gratis" berarti lisensi dan bobot Rp0. Komputasinya tidak gratis:
  24-80 GB VRAM dan unduhan 34-126 GB per model.
- Output hosted gratis bisa antre, dibatasi durasi/resolusi, atau
  berubah syarat sewaktu-waktu. Verifikasi hasil dan syaratnya saat pakai.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED code+deps CPU, MODEL PENDING, generate lokal TIDAK jalan di VM ini**. venv `venv/` 1,7 GB, total folder 1,7 GB.
- Deps terverifikasi import: torch 2.16.0+cpu, diffusers 0.39.0, transformers 4.51.3, opencv 4.11.0, numpy 1.26.4, dashscope/easydict/ftfy ada. flash_attn TIDAK terinstall (butuh CUDA).
- `venv/bin/python Wan2.2/generate.py --help` gagal persis: AssertionError "Torch not compiled with CUDA enabled" di wan/modules/t5.py (device default torch.cuda.current_device()). Ini batas hardware, bukan install gagal.
- Model TIDAK didownload: TI2V-5B ~34,2 GB VRAM >=24 GB; A14B ~126 GB. Jalur kita tetap cloud gratis.
