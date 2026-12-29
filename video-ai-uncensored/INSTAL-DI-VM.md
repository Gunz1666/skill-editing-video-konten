# Instalasi & Tes Video AI di VM ini — 21 Nov 2026

Tugas: instal dan coba pakai skill video AI uncensored (Wan 2.1 + ComfyUI)
DI VM ini, untuk pengguna. Klip tes dari foto karakter
(`~/workspace/your_files/karakter/karakter-reference.jpg`).

**Kesimpulan singkat: ComfyUI berhasil terinstal dan servernya jalan di
port 8188. Generate video TIDAK berhasil — dan tidak bisa berhasil di VM
ini, dengan tiga bukti independen di bawah. Tidak ada video yang
dihasilkan. Jangan ulangi percobaan yang sama di VM ini tanpa GPU.**

## Lingkungan VM (21 Nov 2026, ~17:11–17:40 UTC)

- Python 3.12.3, pip 26.3
- CPU: 4 vCPU terlihat, 1,5 shared CPU untuk cell ini
- RAM: total 7,7 GB, tersedia saat tes ~0,8–1,2 GB (sistem sudah pakai ~6,5–7 GB)
- GPU: **tidak ada** (`nvidia-smi` tidak ditemukan, `torch.cuda.is_available() == False`)
- Disk: 130 GB kosong di `/home/hatch`
- ffmpeg 8.1.2 sudah ada

## 1. ComfyUI — ✅ TERINSTAL & SERVER TERVERIFIKASI

Venv bersama: `~/workspace/custom-skills/video-ai-uncensored/.venv`
(2,4 GB) — dipakai juga untuk Wan.

- `torch 2.15.0+cpu`, `torchvision 0.29.2+cpu` (dari
  `download.pytorch.org/whl/cpu`) — instal berhasil, exit 0.
- `pip install -r comfyui/requirements.txt` **GAGAL 2x** (exit 1):
  download wheel `comfyui_workflow_templates_media_image-0.3.160`
  (89,4 MB) macet di 59,2 MB, 0 byte setelah resume — 6x percobaan
  pertama, lalu 21x percobaan kedua. File lain (100 MB, 94 MB, 91 MB)
  berhasil di-download, jadi ini masalah file itu, bukan jaringan umum.
- Solusi: install requirements tanpa baris
  `comfyui-workflow-templates==0.11.114`
  (file `install-logs/comfyui-requirements-no-templates.txt`) —
  **berhasil, exit 0**. Terinstal antara lain: transformers 5.24.0,
  tokenizers 0.23.3, safetensors 0.8.0, einops 0.8.2, aiohttp 3.14.5,
  av 19.0.2, comfy-aimdo 0.6.0, comfy-kitchen 0.2.41,
  comfyui-frontend-package 1.59.10, comfyui-embedded-docs 0.5.17.
  Log: `install-logs/comfyui-core.log`.
- `comfyui/main.py --help` ✅ exit 0.
- Server: `.venv/bin/python comfyui/main.py --cpu --listen 127.0.0.1
  --port 8188 --disable-auto-launch` ✅
  - `curl http://127.0.0.1:8188/` → **HTTP 200, 19.885 byte**
  - `/system_stats` → `comfyui_version 0.46.0`,
    `required_frontend_version 1.59.10`, `ram_total 8319897600`,
    `ram_free 575401984`
  - Log: `install-logs/comfyui-server.log` — `Device: cpu`,
    `Set vram state to: DISABLED`, `pytorch version: 2.15.0+cpu`,
    `ComfyUI version: 0.46.0`, `Starting server … http://127.0.0.1:8188`
  - Ada ERROR non-fatal di log: `comfyui-workflow-templates is not
    installed` — server tetap jalan dan merespon HTTP 200.
  - Server **sudah dimatikan** setelah verifikasi (untuk membebaskan
    RAM, ~500 MB). Perintah start di atas bisa dipakai lagi kapan saja.

## 2. Dependensi Wan 2.1 — ✅ TERINSTAL (sebagian, sengaja)

- `pip install diffusers accelerate opencv-python-headless imageio
  easydict ftfy imageio-ffmpeg "huggingface_hub[cli]" tqdm` →
  **exit 0**. Terverifikasi: diffusers 0.43.0, accelerate 1.16.0.
  Log: `install-logs/wan-deps.log`.
- Sengaja **tidak** diinstal: `flash_attn` (butuh build CUDA, tidak
  ada GPU), `gradio` (tidak perlu untuk CLI `generate.py`),
  `dashscope` (prompt extension, tidak perlu).
- Catatan konflik: Wan `requirements.txt` minta `numpy>=1.23.5,<2`,
  tapi venv ini memakai **numpy 2.5.4** (dibawa torch 2.15). Belum
  diuji apakah Wan jalan dengan numpy 2 — tidak sempat diuji karena
  blocker di bawah terjadi lebih dulu (import gagal sebelum numpy
  dipakai).

## 3. Download checkpoint Wan2.1-T2V-1.3B — ❌ DIHENTIKAN (terlalu besar & terlalu lambat)

Perintah: `.venv/bin/hf download Wan-AI/Wan2.1-T2V-1.3B
--local-dir models/Wan2.1-T2V-1.3B`
(hf CLI 2.4.0, dari `huggingface_hub[cli]`)

- **Ukuran sebenarnya 17,6 GB — BUKAN ~2,6 GB** seperti tertulis di
  SKILL.md / RINGKASAN.md. File di repo (dicek via halaman
  Hugging Face `Wan-AI/Wan2.1-T2V-1.3B/tree/main`):
  - `diffusion_pytorch_model.safetensors` — **5,68 GB** (DiT 1.3B)
  - `models_t5_umt5-xxl-enc-bf16.pth` — **11,4 GB** (text encoder T5)
  - `Wan2.1_VAE.pth` — **508 MB**
  - sisanya: config, README, LICENSE, contoh, tokenizer (~28 MB)
- Download mulai 17:31 UTC, dihentikan 17:36 UTC (~5,5 menit):
  - Total tertulis: **~29 MB** (hanya file-file kecil: README,
    LICENSE, config.json, assets, contoh, tokenizer)
  - Ketiga file checkpoint besar: **0 byte** (file `.incomplete`
    berukuran 0 di `.cache/huggingface/download/`)
  - Kecepatan terukur dari `/proc/<pid>/io`: write_bytes naik
    ~110 KB dalam 2 menit (~57 KB/s pada file besar)
  - Estimasi kasar: 17,6 GB dengan kecepatan itu = **berhari-hari**
- Sesuai instruksi tugas ("kalau terlalu lambat, catat dan berhenti,
  jangan paksa"), download **dihentikan** (`kill` PID 8250,
  terkonfirmasi mati, tidak ada proses `hf download` lagi).
- Hasil di disk: `models/Wan2.1-T2V-1.3B/` hanya 28 MB file kecil,
  **tidak ada checkpoint**. Folder dibiarkan apa adanya supaya
  `hf download` bisa resume nanti di mesin lain (file `.incomplete`
  dan `.lock` masih ada).
- Log: `install-logs/wan-download.log` (hanya warning
  "unauthenticated requests"), start/stop di
  `install-logs/wan-download-start.txt` /
  `install-logs/wan-download-stop.txt`.

## 4. Tes generate klip — ❌ TIDAK BISA JALAN DI VM INI (3 bukti)

### Bukti A — `generate.py` gagal di import, sebelum checkpoint apa pun

```
$ .venv/bin/python wan21/generate.py --help
Traceback ... File "wan21/wan/modules/t5.py", line 478, in T5EncoderModel
    device=torch.cuda.current_device(),
...
AssertionError: Torch not compiled with CUDA enabled
```

`T5EncoderModel.__init__` memakai `device=torch.cuda.current_device()`
sebagai default argument — dievaluasi saat definisi fungsi, jadi
**import `wan` saja sudah gagal** dengan torch CPU. Ini blocker
keras, independen dari checkpoint / RAM / kecepatan. Direproduksi
2x (sebelum dan sesudah instal dependensi Wan).
Satu-satunya jalan: patch kode upstream Wan (ganti default device
ke CPU) — tidak dilakukan di tugas ini, dan tetap tidak menyelesaikan
bukti B.

### Bukti B — RAM tidak cukup untuk memuat model

- T5 umt5-xxl bf16: **11,4 GB** — sendiri sudah lebih besar dari
  total RAM VM (7,7 GB) dan batas cell (~6 GB).
- DiT 1.3B: 5,68 GB. VAE: 0,5 GB.
- Total yang harus dimuat: **>17 GB**, vs RAM tersedia ~1 GB saat tes.
- README Wan sendiri: T2V-1.3B butuh **8,19 GB VRAM** minimum, dan
  video 5 detik 480P di RTX 4090 butuh ±4 menit. Di CPU VM ini
  (1,5 CPU) waktunya akan berorde jam per klip — kalaupun muat.

### Bukti C — Model yang diizinkan tidak bisa I2V dari foto karakter

- `Wan2.1-T2V-1.3B` adalah **Text-to-Video saja** — tidak ada
  parameter `--image`. Klip dari foto karakter butuh **I2V-14B**
  (~28 GB, dilarang di-download dalam tugas ini).
- Jadi kalaupun T2V-1.3B berhasil di-download dan dijalankan, hasilnya
  adalah video dari teks saja — **wajah karakter tidak akan konsisten
  dengan foto referensi**, karena foto tidak dipakai sebagai input.

**Tidak ada video yang dihasilkan.** Tidak ada file baru di
`~/workspace/your_files/karakter/` (isinya tetap:
`karakter-reference.jpg`, `episode-1-kamar-mandi.md`,
`load-button-marked.jpg`).

## Rekomendasi selanjutnya

1. **Jangan ulangi di VM ini.** Butuh mesin GPU. Pilihan paling
   realistis untuk pengguna:
   - **VPS GPU sewa (RunPod / Vast.ai): RTX 4090 24 GB** untuk
     I2V-14B-720P (foto karakter → klip 5 detik, 1280x720) — ini
     satu-satunya jalur untuk wajah konsisten dari foto.
   - Atau PC sendiri RTX 4060 8 GB ke atas — hanya cukup untuk
     T2V-1.3B teks saja (tanpa foto), bukan I2V.
   - Atau ComfyUI Cloud (berbayar, aturan cloud berlaku).
2. Di mesin GPU itu: instal **torch CUDA** (bukan CPU), lalu
   `pip install -r requirements.txt` ComfyUI + Wan (termasuk
   `flash_attn`), lalu resume download dengan perintah yang sama
   (`hf download Wan-AI/Wan2.1-I2V-14B-720P` untuk I2V — atau
   `Wan-AI/Wan2.1-T2V-1.3B` kalau hanya mau tes teks).
   File `models/Wan2.1-T2V-1.3B/` (28 MB) dan `.venv` di VM ini
   **tidak bisa dipakai ulang** di mesin GPU (venv berisi torch CPU).
3. Setelah mesin GPU ada: generate **1 klip tes 5 detik** dari
   `karakter-reference.jpg` dulu, cek wajahnya, baru lanjut ke
   30–60 klip Episode 1. Alur pecah-klip + gabung ffmpeg/CapCut
   tetap seperti di `RINGKASAN.md`.
4. Perbaiki SKILL.md Wan: ukuran T2V-1.3B bukan "~2,6 GB" tapi
   **17,6 GB** (DiT 5,68 GB + T5 11,4 GB + VAE 0,5 GB), dan
   T2V-1.3B **tidak bisa I2V**. Ini kesalahan faktual yang membuat
   perkiraan waktu/biaya jauh meleset.
5. ComfyUI di VM ini **bisa dipakai lagi** untuk hal lain yang
   tidak butuh model video (UI, workflow, tes node), dengan perintah
   start di bagian 1 — tapi generate video Wan/Hunyuan tetap butuh
   GPU + checkpoint.
