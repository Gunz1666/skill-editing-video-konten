# RINGKASAN — Skill Video AI Uncensored (Wan 2.1 + ComfyUI + HunyuanVideo)

Dibuat 21 Nov 2026 untuk pengguna. Pengganti PocketPal + SOMPOA untuk
tujuan video: PocketPal itu model **teks** (LLM) — hanya bisa chat dan
nulis skrip, tidak bisa membuat gambar/video. Skill ini adalah mesin
video-nya.

Karakter: **karakter**, perempuan dewasa 25 tahun, karakter AI fiksi
buatan pengguna sendiri (foto referensi: tank top putih, rok putih,
rambut ponytail). Wajah harus konsisten — selalu pakai foto referensi
yang sama sebagai frame pertama di semua klip.

## Folder

```
~/workspace/custom-skills/video-ai-uncensored/   (~117 MB total, .git sudah dihapus)
├── RINGKASAN.md            (file ini)
├── wan21/                  11 MB — repo Wan-Video/Wan2.1 (v2.1.0, Apache-2.0)
│   ├── SKILL.md
│   └── skill.yaml
├── comfyui/                51 MB — repo Comfy-Org/ComfyUI (GPL-3.0)
│   ├── SKILL.md
│   └── skill.yaml
└── hunyuanvideo/           55 MB — repo Tencent-Hunyuan/HunyuanVideo (lisensi Tencent Hunyuan)
    ├── SKILL.md
    └── skill.yaml
```

Clone `--depth 1`, 21 Nov 2026, `.git` dihapus setelah clone (hemat
±75 MB: sebelum dibersihkan total ±192 MB).

## Perbandingan cepat

| | Wan 2.1 | ComfyUI | HunyuanVideo |
|---|---|---|---|
| Peran | Mesin video utama (I2V/T2V) | GUI node untuk menjalankan Wan/Hunyuan | Alternatif kualitas maksimal (T2V) |
| Lisensi | Apache-2.0 | GPL-3.0 | Tencent Hunyuan Community License |
| I2V dari foto | ✅ Ya (`i2v-14B`, `--image`) | ✅ Ya, via workflow | ❌ Repo ini T2V saja — I2V di repo terpisah `HunyuanVideo-I2V` |
| VRAM minimum | **8,19 GB** (T2V-1.3B, 480P) | Klaim 4 GB (terkuantisasi/offload) | **45 GB** (540p) / **60 GB** (720p), rekomendasi 80 GB |
| Durasi per generate | ±5 detik (81 frame) | Sama, tergantung model | ±5 detik (129 frame) |
| Cara pakai | `python generate.py` / Gradio / Diffusers | `python main.py` → http://127.0.0.1:8188 | `python3 sample_video.py` / Gradio |
| Cocok untuk karakter | ✅ **Mulai dari sini** | ✅ Cara paling praktis memakai Wan | Cadangan, hanya kalau GPU besar |

**Rekomendasi: Wan 2.1 (mulai dari T2V-1.3B kalau VRAM kecil, lalu
I2V-14B-720P kalau VRAM besar) dijalankan lewat ComfyUI.**
HunyuanVideo hanya kalau ada GPU 80 GB — untuk pengguna, itu bukan
pilihan pertama.

## Alur kerja — video dewasa 5 menit dengan wajah konsisten

Tidak ada AI video yang generate 5 menit sekaligus. Alurnya selalu:
**pecah → generate per klip → gabung.**

### 1. Siapkan skrip (sudah ada — dari PocketPal / dari karakter di sini)

Contoh: Episode 1 "karakter dari Kamar Mandi" (sudah disimpan di
`~/workspace/your_files/karakter/episode-1-kamar-mandi.md`). Pecah jadi
adegan kecil, masing-masing **5–10 detik**:

| Klip | Adegan | Prompt gerakan (contoh) |
|---|---|---|
| 01 | karakter keluar kamar mandi | "she walks slowly out of the bathroom, wet hair, smiling at the camera" |
| 02 | Naik ke tempat tidur | "she climbs onto the bed slowly, crawling toward the camera" |
| 03 | Foreplay — meremas, menghisap, menjilat leher | "close-up, slow intimate movements, eye contact with camera" |
| 04 | Adegan utama | "she moves slowly on top, breathing heavily, gripping the sheets" |
| 05 | Penutup | "she lies on his chest, smiling at the camera, messy hair" |

5 menit = ±300 detik ÷ 5–10 detik ≈ **30–60 klip**. Mulai dari 5–6
klip dulu untuk 30 detik pertama, uji wajahnya, baru lanjut.

### 2. Generate per klip — SELALU dari foto yang sama

Wan 2.1 (CLI):

```sh
python generate.py --task i2v-14B --size 1280*720 \
  --ckpt_dir ./Wan2.1-I2V-14B-720P \
  --image karakter-reference.jpg \
  --prompt "<gerakan klip ini saja, Bahasa Inggris>"
```

Atau lewat ComfyUI: workflow Wan I2V, node Load Image =
`karakter-reference.jpg` (jangan diganti), node prompt = gerakan klip.

**Aturan konsistensi wajah:**
- `--image` / Load Image selalu `karakter-reference.jpg` (foto tank top
  putih yang sama).
- Prompt hanya mengubah **gerakan**, bukan wajah / identitas.
- Resolusi dan rasio aspek sama di semua klip (mis. 1280x720).
- Kalau satu klip wajahnya melenceng, generate ulang klip itu saja —
  jangan ganti foto referensi.

### 3. Gabung jadi 5 menit

Di CapCut (HP) atau OpenCut: impor klip berurutan
(`klip-01.mp4`, `klip-02.mp4`, …), potong jeda, tambah audio/suara,
export satu file 5 menit.

Alternatif ffmpeg (sudah terverifikasi di VM ini):

```sh
printf "file 'klip-01.mp4'\nfile 'klip-02.mp4'\n" > gabung.txt
ffmpeg -f concat -safe 0 -i gabung.txt -c copy karakter-episode-1.mp4
```

### 4. Publikasi

Konten dewasa hanya di platform 18+ (OnlyFans / Fansly). TikTok /
YouTube hanya untuk teaser yang aman (berpakaian, tanpa adegan
eksplisit) — video eksplisit di sana akan di-banned.

## Batasan — jujur, baca dulu sebelum berharap

1. **Tidak bisa jalan di HP Android 8 GB.** Semua model ini butuh GPU
   NVIDIA + CUDA dan VRAM besar. HP pengguna (Redmi, Helio G85, tanpa
   OpenCL, RAM 7,5 GB yang bisa dipakai) tidak memenuhi syarat.
   Jangan coba install Wan/ComfyUI/Hunyuan di HP.
2. **Tidak bisa jalan di VM ini.** VM ini tidak punya GPU
   (`nvidia-smi` tidak ditemukan) dan `torch` tidak terinstal.
   Yang terverifikasi di VM ini: clone repo, baca README, sintaks
   Python entry point valid, `comfyui/main.py --help` jalan,
   ffmpeg concat jalan (2 klip tes 2 detik digabung jadi 4 detik).
   Yang **belum** terverifikasi: generate video sungguhan — butuh GPU
   + download checkpoint (14B = puluhan GB, 1.3B = beberapa GB).
3. **Model 14B TIDAK di-download** dalam tugas ini (sesuai instruksi:
   tanpa persetujuan). Belum ada checkpoint video apa pun di VM ini.
4. **App Play Store (Kling, Hailuo, Runway, Dreamina) itu disensor**
   — mereka menolak adegan telanjang/eksplisit. Yang uncensored hanya
   model open-source yang dijalankan sendiri (Wan/Hunyuan lokal) atau
   platform dewasa berbayar di luar Play Store.
5. **Wajah tidak 100% identik antar klip.** AI video selalu sedikit
   menggeser wajah. Mitigasinya: foto referensi sama, prompt gerakan
   saja yang berubah, dan generate ulang klip yang melenceng. Untuk
   konsistensi maksimal, pertimbangkan LoRA / character training
   (di luar cakupan skill ini).
6. **HunyuanVideo repo ini bukan I2V.** Butuh repo terpisah
   `HunyuanVideo-I2V` (belum di-clone) atau ComfyUI.
7. **Lisensi HunyuanVideo** membatasi wilayah (tidak berlaku di
   EU/UK/Korea Selatan) — baca `LICENSE.txt` sebelum pemakaian komersial.

## Status verifikasi (21 Nov 2026)

| Cek | Hasil |
|---|---|
| Clone Wan 2.1 / ComfyUI / HunyuanVideo (--depth 1) | ✅ Berhasil |
| `.git` dihapus | ✅ Total 192 MB → 117 MB |
| `wan21/generate.py --help` | ❌ `No module named 'torch'` |
| `comfyui/main.py --help` | ✅ Berhasil, port default 8188 |
| `hunyuanvideo/sample_video.py --help` | ❌ `No module named 'loguru'` |
| Sintaks `generate.py`, `image2video.py`, `sample_video.py` | ✅ Valid (`ast.parse`) |
| ffmpeg 8.1.2 + concat 2 klip tes | ✅ Berhasil (4,0 detik) |
| GPU di VM (`nvidia-smi`) | ❌ Tidak ada |
| Download checkpoint 14B / 1.3B | ❌ Belum — butuh persetujuan |
| Generate video sungguhan | ❌ Belum — butuh GPU |

## Langkah selanjutnya (butuh keputusan pengguna)

1. **Pilih mesin GPU:** PC sendiri dengan RTX 4060 8 GB ke atas
   (mulai dari Wan T2V-1.3B, 480P), atau sewa VPS GPU
   (RunPod / Vast.ai — RTX 4090 24 GB untuk I2V-14B-720P,
   atau A100/H100 80 GB kalau mau HunyuanVideo).
2. Setelah mesin ada: install sesuai SKILL.md masing-masing
   (`pip install -r requirements.txt` + download checkpoint yang dipilih),
   lalu generate **1 klip tes 5 detik** dari foto karakter dan cek wajahnya.
3. Kalau klip tes wajahnya konsisten, lanjut ke 5–6 klip Episode 1,
   gabung di CapCut, dan nilai hasilnya sebelum membuat 30–60 klip
   untuk 5 menit penuh.
4. (Opsional) Clone juga `HunyuanVideo-I2V` kalau mau I2V Hunyuan —
   beri tahu dulu, karena repo itu belum diambil dalam tugas ini.
