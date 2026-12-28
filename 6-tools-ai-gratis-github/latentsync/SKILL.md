---
name: latentsync
description: LatentSync (ByteDance) - lip-sync video diffusion. Code-only di VM ini, belum diinstall/dijalankan (execution-risk check + butuh GPU VRAM besar).
---

# LatentSync

## Status
- **CODE-ONLY, BELUM DIINSTALL, BELUM DIJALANKAN** (cek 24 Dec 2026).
- Clone `--depth 1` selesai, lalu hasil clone **gagal execution-risk check** sistem.
  Sesuai aturan: tidak menjalankan/import/install/test kode repo ini, dan tidak
  menjalankan git/package-manager di dalamnya, sampai ada persetujuan eksplisit
  lanjut untuk repo ini. Isi repo hanya dibaca sebagai teks
  (README, requirements.txt, setup_env.sh).
- Checkpoint **tidak** didownload (multi-GB, sesuai batas tugas).
- Gratis/open-source, tanpa API key untuk inference lokal. Tidak ada pembayaran.

## Source / lisensi / commit
- Repo: https://github.com/bytedance/LatentSync
- Model: https://huggingface.co/ByteDance/LatentSync-1.6
  (cardData license di HF: `openrail++` untuk bobot model; beda dari lisensi kode)
- Lisensi kode: Apache-2.0 (GitHub API)
- Commit HEAD saat cek: `a229c3948406bc2cf6eaf4873e662e70c6a04746` (2025-06-20, via GitHub API)
- Aktivitas: pushed_at 2025-06-20, ~6.449 stars, ~1.031 forks, repo ~9.641 KB (GitHub API)
- Clone lokal: `~/workspace/custom-skills/6-tools-ai-gratis-github/latentsync/repo/` (~19 MB di disk, termasuk aset demo)

## Fungsi
Lip-sync end-to-end berbasis latent diffusion (Stable Diffusion) + Whisper audio
embedding: video wajah + audio -> video bibir sinkron. Versi 1.6 dilatih di
512x512. Ada Gradio app dan CLI inference di repo.

## Requirements (dari requirements.txt / setup_env.sh, dibaca sebagai teks)
- Upstream menyiapkan conda env Python 3.10.13 + ffmpeg (conda-forge) +
  paket sistem libgl1 (apt, butuh sudo) — tidak dijalankan di VM ini.
- torch==2.5.1, torchvision==0.20.1 dari index PyTorch CUDA 12.1,
  diffusers==0.32.2, transformers==4.48.0, decord, accelerate, einops,
  omegaconf, opencv-python, mediapipe, librosa, scenedetect, ffmpeg-python,
  imageio(-ffmpeg), lpips, face-alignment, gradio==5.24.0, huggingface-hub,
  numpy==1.26.4, kornia, insightface, onnxruntime-gpu, DeepCache
- Pin lama (2025): risiko konflik di Python 3.12 VM; upstream menargetkan 3.10.
- Install deps = torch CUDA multi-GB. Tidak ada setup.py/pyproject di root;
  install murni dari requirements.txt.

## Ukuran model (HuggingFace API, blobs=true, tidak didownload)
- Inference saja: `latentsync_unet.pt` ~5.072,2 MB + `whisper/tiny.pt` ~75,6 MB
  = **~5.147,8 MB**
- Total repo HF LatentSync-1.6: ~9.635,8 MB (termasuk `stable_syncnet.pt`
  ~1.605,3 MB untuk training/eval dan auxiliary lain s.d. ~2.023,8 MB)

## Batas VM ini (penentu utama)
- README: VRAM minimum inference **8 GB (v1.5)** / **18 GB (v1.6)**;
  training 20-55 GB VRAM tergantung config.
- VM ini CPU-only, RAM 7,8 GB total (sangat ketat saat cek). Inference praktis
  tidak bisa jalan di sini, bahkan sebelum soal execution-risk check.
- Kesimpulan: referensi kode saja. Untuk generate sungguhan perlu GPU
  >=18 GB VRAM (v1.6) atau layanan/hosted demo di luar VM.

## Cara menjalankan (setelah ada izin lanjut + ada GPU)
1. Minta persetujuan lanjut khusus repo ini dulu (execution-risk check di atas).
2. Siapkan env Python 3.10 terpisah + ffmpeg, install requirements upstream,
   download checkpoint inference (~5,15 GB) dari HuggingFace ByteDance/LatentSync-1.6.
3. Jalankan Gradio app / CLI inference upstream dengan video + audio input.
   Parameter README: inference_steps 20-50, guidance_scale 1.0-3.0.
4. Hanya proses wajah/suara sendiri atau dengan izin; jangan buat deepfake orang lain.

## Verifikasi
- Terverifikasi: repo ada, lisensi kode, stars/activity, commit HEAD (GitHub API);
  README + requirements + setup script dibaca sebagai teks; ukuran checkpoint
  via HF API; clone depth-1 ada di disk (~19 MB); kebutuhan VRAM dari README.
- TIDAK terverifikasi: import, `--help`, inference. Sengaja tidak dijalankan
  karena execution-risk check + tidak ada GPU + checkpoint tidak didownload.
- Catatan teks: kode memakai subprocess shell=True untuk ffmpeg/util di beberapa
  file (terlihat pada grep teks terbatas sebelum scan dihentikan security notice).
  Ini pola umum pipeline video, tapi tetap bukan jaminan keamanan; belum diaudit penuh.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED code+deps, CHECKPOINT PENDING**. venv `venv/` 3,1 GB, total folder 3,1 GB.
- Deps CPU terverifikasi: torch 2.16.0+cpu, diffusers 0.32.2, transformers 4.48.0, opencv 5.1.0, librosa 1.0.1, gradio 5.24.0, decord 0.6.0, insightface 2.2, mediapipe 1.5.0, face-alignment 1.5.0, onnxruntime (CPU, ganti onnxruntime-gpu upstream).
- `PYTHONPATH=repo venv/bin/python repo/scripts/inference.py --help` jalan. Catatan: unset no_proxy/NO_PROXY dulu, nilai [::1] bikin httpx/gradio error.
- Checkpoint TIDAK didownload: inference ~5,15 GB (latentsync_unet.pt ~5,07 GB + whisper/tiny.pt ~76 MB) dari HuggingFace ByteDance/LatentSync-1.6. Inference tetap butuh VRAM 18 GB (v1.6), tidak praktis di VM CPU ini.
