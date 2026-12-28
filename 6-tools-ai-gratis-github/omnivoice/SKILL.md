---
name: omnivoice
description: OmniVoice (k2-fsa) - zero-shot TTS / voice cloning 600+ bahasa. Code-only di VM ini, belum diinstall/dijalankan (execution-risk check + model/GPU berat).
---

# OmniVoice

## Status
- **CODE-ONLY, BELUM DIINSTALL, BELUM DIJALANKAN** (cek 24 Dec 2026).
- Clone `--depth 1` selesai, lalu hasil clone **gagal execution-risk check** sistem.
  Sesuai aturan: tidak menjalankan/import/install/test kode repo ini, dan tidak
  menjalankan git/package-manager di dalamnya, sampai ada persetujuan eksplisit
  lanjut untuk repo ini. Isi repo hanya dibaca sebagai teks (README, pyproject).
- Model **tidak** didownload (multi-GB, sesuai batas tugas).
- Gratis/open-source, tanpa API key untuk model lokalnya. Tidak ada pembayaran.

## Source / lisensi / commit
- Repo: https://github.com/k2-fsa/OmniVoice
- Model: https://huggingface.co/k2-fsa/OmniVoice
- Lisensi kode: Apache-2.0 (GitHub API + pyproject.toml `license = "Apache-2.0"`, v0.2.1)
- Commit HEAD saat cek: `e3c7218c3b4ed7271d712a47f88085bda802bada` (2026-12-11, via GitHub API)
- Aktivitas: pushed_at 2026-12-21, ~18.716 stars, ~2.758 forks, repo ~1.167 KB (GitHub API)
- Clone lokal: `~/workspace/custom-skills/6-tools-ai-gratis-github/omnivoice/repo/` (~2,0 MB di disk)

## Fungsi
Zero-shot text-to-speech 600+ bahasa, voice cloning dari audio referensi pendek
(README: 3-10 detik), voice design lewat atribut speaker, output 24 kHz.
Entry point yang dideklarasikan pyproject: `omnivoice-infer`,
`omnivoice-infer-batch`, `omnivoice-demo`, `omnivoice-merge-lora`.

## Requirements (dari pyproject.toml, dibaca sebagai teks)
- Python >=3.10 (VM: 3.12, cocok di atas kertas)
- torch>=2.4, torchaudio>=2.4 (uv.lock mengunci torch/torchaudio 2.8.0 dari index
  PyTorch CUDA 12.8 untuk Linux/Windows), transformers>=5.3.0, accelerate,
  pydub, gradio, tensorboardX, webdataset, numpy, soundfile, librosa
- Opsional: extra `tn` (WeTextProcessing, num2words), `eval`, `lora` (peft)
- Build backend: hatchling (tidak ada setup.py/custom install hook di root;
  root hanya pyproject.toml + uv.lock)
- Install deps = torch CUDA multi-GB, jauh di atas batas ringan tugas ini.

## Ukuran model (HuggingFace API, blobs=true, tidak didownload)
- Total repo model: ~3.267,5 MB
  - `model.safetensors` ~2.450,3 MB
  - `audio_tokenizer/model.safetensors` ~805,7 MB
  - `tokenizer.json` ~11,4 MB, sisanya config kecil
- Kalau ref_text dikosongkan, README menyebut Whisper ASR ikut dimuat
  (tambahan download/memori di luar angka di atas).

## Batas VM ini
- VM CPU-only, RAM 7,8 GB (sangat ketat saat cek, ~181 MiB available), tanpa GPU.
- README mencontohkan `device_map="cuda:0"` + float16 (juga mps/xpu);
  jalur CPU tidak didokumentasikan di bagian yang dibaca. Model 3,27 GB +
  torch + aktivasi di RAM sekecil ini tidak realistis untuk dipakai rutin.
- Kesimpulan: simpan sebagai referensi kode saja. Untuk benar-benar generate,
  pakai mesin GPU / HF Space / Colab (disebut di README), bukan VM ini.

## Cara menjalankan (setelah ada izin lanjut eksplisit)
1. Minta persetujuan lanjut khusus repo ini dulu (execution-risk check di atas).
2. Buat venv terpisah di folder tool ini, install PyTorch varian yang sesuai
   hardware lalu paketnya (pip dari PyPI/sumber, atau uv sync) sesuai README upstream.
3. Jalankan demo/CLI entry point di atas; model ~3,27 GB akan terdownload dari
   HuggingFace pada pemakaian pertama. Jangan masukkan API key apa pun.
4. Voice cloning hanya dari suara sendiri / dengan izin pemilik suara.

## Verifikasi
- Terverifikasi: repo ada, lisensi, stars/activity, commit HEAD (GitHub API);
  README + pyproject dibaca sebagai teks; ukuran model via HF API;
  clone depth-1 ada di disk (~2,0 MB).
- TIDAK terverifikasi: import, `--help`, generate audio. Sengaja tidak dijalankan
  karena execution-risk check + tidak ada GPU/RAM cukup + model tidak didownload.
- Scan teks pola `curl|sh`: tidak ditemukan hasil pada grep teks terbatas sebelum
  scan dihentikan oleh security notice; ini bukan jaminan keamanan. Tetap perlakukan
  sebagai kode pihak ketiga yang belum diaudit penuh.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED code+deps, MODEL PENDING**. venv `venv/` 1,9 GB (torch 2.16.0+cpu, torchaudio 2.11.1+cpu), total folder 1,9 GB.
- `venv/bin/omnivoice-infer --help` jalan.
- Model TIDAK didownload: ~3,27 GB dari HuggingFace k2-fsa/OmniVoice. Download saat pertama pakai: `omnivoice/venv/bin/omnivoice-infer --text "..." --output out.wav --device cpu` (akan mengunduh model; CPU/RAM VM ketat, anggap eksperimen lambat).
