# WanGP + FreeVideo + Wan 2.2/ComfyUI — video AI gratis (lokal, tanpa filter)

Skill untuk pengguna: membuat video AI gratis, privat, tanpa filter (uncensored),
dari karakter AI fiksi dewasa Mra/karakter. Dipelajari 24 Nov 2026 dari README
GitHub langsung. TIDAK ada akun dibuat, TIDAK ada model besar di-download,
TIDAK ada foto karakter di-upload selama riset ini.

## Fakta kunci (jujur dulu)

- **VM ini TIDAK BISA jalan lokal**: CPU saja, tanpa GPU (`nvidia-smi` tidak ada),
  RAM 7,7 GB, disk kosong 115 GB. WanGP butuh GPU NVIDIA CUDA (min. 4 GB VRAM
  untuk model tertentu); FreeVideo butuh 8 GB VRAM + 16 GB RAM + NVIDIA compute
  capability 8.0+ (RTX 30xx ke atas). Jadi semua rute di bawah ini HANYA
  bisa jalan di GPU cloud gratis (Colab / Kaggle), bukan di VM ini.
- **Colab T4 gratis**: Tesla T4 15 GB VRAM, RAM 12,67 GB, disk ~113 GB.
  RAM inilah yang membunuh percobaan pengguna 24 Nov 2026 (native Wan2.2
  generate.py TI2V-5B fp32 32 GB: OOM killer saat load model, 8x gagal).
- **Kaggle gratis**: T4 x2 (15 GB VRAM tiap kartu), RAM 29 GB, ~30 jam GPU/minggu,
  `/kaggle/tmp` ~73 GB. RAM 29 GB inilah keunggulan terbesarnya dibanding
  Colab — masalah OOM RAM Colab kemungkinan tidak terjadi di sini.
  BLOKIR saat ini: GPU + Internet Kaggle butuh verifikasi HP / Persona
  (identitas), yang pengguna tunda 23 Nov 2026 ("verifikasi nanti aja").

## 1. WanGP — paling recommended (deepbeepmeep/WanGP)

- Repo: https://github.com/deepbeepmeep/WanGP — 12.214 bintang, 1.925 commit,
  v20.12 (23 Nov 2026). Lisensi: NOASSERTION / "free to use locally", tidak
  pernah minta bayaran. Situs: wangp.ai / wan2gp.ai. Dulu bernama Wan2GP.
- Model video: Wan 2.1/2.2, MiniMax H3, LTX-2/2.3/2.5, HunyuanVideo 1/1.5,
  LongCat, Kandinsky, LTX Video. Plus gambar (Flux, Qwen Image, Krea 2),
  audio/TTS, 3D. Tanpa filter di bobotnya (open-weight, jalan lokal) — tapi
  "uncensored" bukan jaminan: tergantung checkpoint + LoRA yang dipilih.
- Keunggulan untuk GPU miskin: mmgp (memory management), profil VRAM,
  Smart Inputs Chunker (v20.00: video H3 15 detik 1080p dengan 8 GB VRAM),
  Extreme Chunker, kuantisasi int8 / fp8 / GGUF / NV FP4, Lightning LoRA
  4-step, accelerator 2–8 step (H3 pi-H3 2/4 step, DMAD 4/8 step).
  Klaim: model tertentu jalan dengan 4 GB VRAM; 8 GB VRAM cukup untuk mulai.
- Install (manual, RTX 20xx–50xx):
  ```
  git clone https://github.com/deepbeepmeep/Wan2GP.git
  cd Wan2GP
  conda create -n wan2gp python=3.11.14
  conda activate wan2gp
  pip install torch==2.10.0 torchvision==0.25.0 torchaudio==2.10.0 --index-url https://download.pytorch.org/whl/cu130
  pip install -r requirements.txt
  python wgp.py
  ```
  Ada juga one-click `scripts/install.sh` / `run.sh`, Pinokio, WanGP Manager
  (Windows, eksperimental), dan Docker (`./run-docker-cuda-deb.sh`).
  Jalankan: `python wgp.py` (UI web Gradio) atau headless
  `python wgp.py --process my_queue.zip`. Profil T4: `--profile 4 --attention sage`.
- Ukuran model (yang relevan, dari riset 23–24 Nov 2026):
  - Wan 2.2 TI2V-5B: fp32 ~32 GB, fp16 ~10 GB, GGUF Q4_K_M ~3,4 GB transformer
    (+ encoder UMT5 ~3,7–6,7 GB + VAE 1,4 GB = total pipeline ~8,5 GB GGUF).
  - Wan 2.2 I2V-A14B: total ±126 GB (2×57 GB + T5 11 GB) — TIDAK muat di
    disk Colab 113 GB. Jangan coba.
  - MiniMax H3: transformer 33B + encoder Qwen3-VL-32B; BF16 ~66 + ~51 GB,
    tier int8 efisien ~42,5 GB; peak VRAM terukur 39 GB tanpa offload.
- Colab: ada notebook komunitas `Square-Zero-Labs/Wan2GP-on-Colab` — jalan di
  T4 gratis tapi TERBATAS ke **Wan 2.2 TI2V-5B FastWan 480p**. Ada juga artikel
  Civitai "WANGP on Free Google Colab (T4)" — penulisnya sendiri bilang
  hindari Wan 2.2 karena download-nya melebihi kapasitas Colab gratis.
- Kaggle: notebook SUDAH SIAP di repo ini / di workspace pengguna:
  `kayas881/WanGP-Kaggle` — `wangpp.ipynb`, 6 cell. Salinan lokal:
  `~/workspace/your_files/karakter/wangp-kaggle/wangpp.ipynb` dan
  `~/workspace/kaggle-wangp/wangpp.ipynb` (+ README). Cara pakai:
  upload notebook ke Kaggle → Settings → Accelerator GPU T4 x2, Internet On
  → jalankan cell 1–5 → **restart kernel** → jalankan cell terakhir
  (`wgp.py --share --profile 4 --attention sage`, port 7861) → buka link
  Gradio. Per README-nya: ~9–15 menit per video di T4, 480p direkomendasikan.
  Catatan: notebook ini dari 23 Nov 2026 dan memakai WanGP versi lama
  (Wan2GP); cek dulu apakah masih cocok dengan WanGP v20.12 sebelum dipakai.

## 2. FreeVideo — MiniMax H3 di 8 GB VRAM (FlashML-org/FreeVideo)

- Repo: https://github.com/FlashML-org/FreeVideo — 4.836 bintang,
  v0.5.0 (10 Nov 2026), lisensi kode Apache-2.0. Model: MiniMax H3
  (Video DeltaNet / VDN-H3, 8-step), video+audio native, T2V/I2V,
  first/last frame, LoRA komunitas. Jalan sebagai plugin ComfyUI.
- Klaim: 8 GB VRAM + 16 GB RAM, NVIDIA compute 8.0+ (RTX 30xx+), adaptif
  (int8 di GeForce RTX 30/40/50, FP8 di workstation/datacenter).
  Install Linux: `git clone …/FreeVideo.git && cd FreeVideo && ./setup.sh`
  (atau sebagai custom node: clone ke `ComfyUI/custom_nodes`, lalu
  Workflow → Browse Templates → FreeVideo → FreeVideo-All-in-One).
- **KENAPA INI BUKAN PILIHAN UTAMA untuk pengguna (jujur):**
  - MiniMax H3 itu BESAR: transformer 33B + text encoder Qwen3-VL-32B.
    Klaim "8 GB VRAM" hanya tercapai lewat streaming/offload berat —
    dan butuh RAM 16 GB minimum. Colab cuma 12,67 GB RAM (di bawah minimum),
    Kaggle 29 GB RAM cukup, tapi kecepatan di T4 akan sangat lambat
    (bandingkan: Wan TI2V-5B saja 16 menit/langkah di T4 Colab, 24 Nov 2026).
  - Lisensi model MiniMax H3 Community License punya batasan teritorial
    dan acceptable-use — bukan Apache-2.0 seperti Wan.
  - MiniMax H3 hosted jelas memfilter NSFW; versi lokal open-weight
    tidak punya filter di bobot, tapi itu belum pernah dibuktikan untuk
    konten Mra, dan modelnya jauh lebih berat daripada Wan 2.2 5B.
  - Jadi: menarik untuk video+audio di GPU besar, TIDAK cocok untuk
    T4 gratis pengguna saat ini.

## 3. Wan 2.2 + ComfyUI (klasik, sudah terbukti jalan di Colab pengguna)

- Model: Wan-AI/Wan2.2, Apache-2.0, open-weight. TI2V-5B (text+image→video,
  720p, 24 fps) adalah yang paling ringan; I2V-A14B jauh lebih berat.
- Yang SUDAH terbukti di Colab pengguna (24 Nov 2026, akun pengguna):
  ComfyUI 0.46.0 + node city96/ComfyUI-GGUF, 3 file GGUF total ~8,5 GB
  (`wan2.2-ti2v-5B-turbo-Q4_K_M.gguf` 3,4 GB + `umt5-xxl-encoder-Q4_K_M.gguf`
  3,7 GB + `wan2.2_vae.safetensors` 1,4 GB), workflow tervalidasi,
  generate jalan TANPA OOM (VRAM puncak 10,4/15,3 GB). Masalahnya hanya
  KECEPATAN: 1 step sampler 16 mnt 32 dtk → 20 step ≈ 5,5 jam untuk
  81 frame 1280×704. Opsi pendek (17 frame, 8 step, 1280×704) ≈ 25–30 mnt.
- LoRA NSFW: banyak di Civitai / Hugging Face, tapi TIDAK ada satu pun
  yang diverifikasi di riset ini — jangan klaim ada LoRA NSFW yang pasti
  jalan sebelum dicoba.

## 4. Katalog awesome-uncensored-ai-video-models (Anil-matcha)

- Repo: https://github.com/Anil-matcha/awesome-uncensored-ai-video-models
  — 35 bintang, last reviewed 2026-09-29; file `UNCENSORED-MODELS.md`
  last reviewed 2026-08-06. Salinan lokal di `repos/awesome-uncensored-ai-video-models/`.
- Isinya: kandidat open-weight lokal (Wan 2.1/2.2, LTX-2/2.3, HunyuanVideo
  1.5) + endpoint hosted/API "Spicy" (Wan 2.5/2.6/2.7, Seedance 2.0/2.5,
  MiniMax H3 Spicy, Kling 3.0) — semuanya **community-reported / needs
  review, BUKAN terverifikasi**, dan endpoint hosted-nya BERBAYAR
  (mis. via muapi.ai). Daftar "community-labeled local variants": KOSONG
  (tidak ada entri). Jadi katalog ini berguna sebagai peta, bukan solusi
  gratis yang siap pakai. Peringatan katalog sendiri: "uncensored" bukan
  istilah teknis standar; perilaku tergantung checkpoint, pipeline, dan
  provider — dan jangan pakai untuk konten non-konsensual / anak di bawah umur.

## Rute yang paling mungkin (urutan coba)

1. **WanGP di Kaggle (T4 x2, RAM 29 GB)** — paling mungkin: RAM besar
   menyelesaikan OOM yang membunuh Colab, notebook `wangpp.ipynb` sudah
   siap, profil 4 + SageAttention + Lightning LoRA 4-step + 480p.
   Syarat: selesaikan verifikasi HP/Persona Kaggle dulu (ditunda pengguna).
2. **WanGP di Colab (T4, RAM 12,67 GB)** — bisa dicoba tanpa verifikasi
   identitas, tapi risiko OOM RAM sama seperti percobaan 24 Nov; pakai
   Wan 2.2 TI2V-5B FastWan 480p + 4 step saja, dan tunggu kuota GPU
   Colab pulih (habis 24 Nov 2026).
3. **ComfyUI + Wan 2.2 GGUF di Colab** — sudah terbukti jalan tanpa OOM,
   tapi lambat (klip pendek 17 frame/8 step ≈ 25–30 mnt; klip penuh 5 dtk
   ≈ 5,5 jam). Cocok untuk klip tes 1 detik.
4. **FreeVideo / MiniMax H3** — JANGAN dulu di T4 gratis (terlalu berat).
5. **WAMU / HF ZeroGPU** — kuota akun Mra-166 habis; reset ~16:51 WIB
   25 Nov 2026 (66 detik tersisa vs 80 detik diminta). Coba lagi besok.

## Aturan yang berlaku (dari pengguna)

- Video Mra/karakter JANGAN PUBLIC — privat, hanya pengguna.
- JANGAN upload foto/video Mra ke layanan apa pun kalau privasinya belum
  dipastikan privat.
- Mra adalah karakter AI fiksi dewasa (25 tahun) buatan pengguna pakai Grok,
  bukan orang nyata.
- Setiap akun baru: tanya email dulu ke pengguna.
- Jangan bayar apa pun tanpa persetujuan pengguna.
