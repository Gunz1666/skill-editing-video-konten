# RIFE — SKILL

> Real-Time Intermediate Flow Estimation — interpolasi frame video dengan AI: ubah video 30fps jadi 60fps atau buat efek slow-motion halus. Paper ECCV 2022.

- **Sumber:** https://github.com/hzwer/ECCV2022-RIFE
- **Versi di folder ini:** tidak terbaca — clone tertunda (lihat status di bawah)
- **Lisensi:** MIT
- **Bahasa:** Python (PyTorch)
- **Dipakai di postingan:** @e1genqq — "GTA 6 clips studio in 22 repos"

## ⚠️ Status clone

**Repo belum ter-clone ke folder ini.** Clone tidak sempat dimulai karena sistem memunculkan execution-risk check saat proses clone grup ini masih berjalan. Folder ini untuk sementara hanya berisi `SKILL.md` dan `skill.yaml` (dokumentasi dari README GitHub).

Untuk melengkapi nanti (setelah ada persetujuan lanjut): hapus dulu folder stub ini, lalu jalankan `git clone --depth 1 https://github.com/hzwer/ECCV2022-RIFE RIFE` dan hapus `.git` di dalamnya.

## Apa fungsinya

RIFE (Megvii, paper ECCV 2022) mengestimasi "intermediate flow" untuk membuat frame baru di antara dua frame yang ada:

- **Interpolasi frame video** — 2x (`--exp=1`), 4x (`--exp=2`), sampai 16x (`--exp=4`) dari sepasang gambar; mendukung arbitrary-timestep (RIFEm).
- **Cepat** — 30+ FPS untuk interpolasi 2x 720p di GPU 2080Ti (klaim README); jauh lebih ringan dibanding metode interpolasi lama.
- **Slow-motion** — hasilkan video slow-mo halus dari footage biasa (`--fps=60`).
- **Interpolasi gambar** — dari 2 gambar, hasilkan 16 frame antaranya (`inference_img.py`).
- **Model-model:** HD (default), RIFE_m, v4.7–v4.10 (dioptimasi untuk anime), 4.22.lite (cocok untuk post-processing video hasil diffusion model).
- **Aplikasi terkait:** RIFE-App, FlowFrames, SVFI, Squirrel-RIFE, RIFE-ncnn-vulkan, VapourSynth-RIFE, vs-mlrt, Practical-RIFE (fork yang lebih praktis).
- **Kualitas terukur (paper):** UCF101 PSNR 35.28 / SSIM 0.969; Vimeo90K PSNR 35.62 / SSIM 0.978; MiddleBury IE 1.956.

## Kapan dipakai (pipeline pengguna)

Pipeline editing otomatis **VOD → cari reaksi → potong → punch in → caption → kirim**:

| Tahap | Peran RIFE |
|---|---|
| Potong | **Slow-motion reaksi** — momen reaksi yang diregang jadi slow-mo halus jauh lebih dramatis dan "clip-able" untuk Reels/TikTok |
| Punch in | Transisi zoom yang di-interpolasi lebih halus |
| Kualitas | Naikkan frame rate klip 30fps → 60fps supaya gerakan terlihat buttery di layar 120Hz; haluskan klip hasil rekaman dengan frame rate rendah |
| Efek | Efek "freeze + slow push" pada momen puncak reaksi |

RIFE adalah **finishing effect**, bukan alat potong: pakai di akhir, hanya pada segmen pendek yang sudah terpilih (beberapa detik), bukan pada VOD utuh.

## Cara pakai minimal

### 1. Instal

```bash
git clone https://github.com/hzwer/ECCV2022-RIFE.git
cd ECCV2022-RIFE
pip3 install -r requirements.txt
```

Lalu unduh model pre-trained HD dan letakkan di `train_log/` (link Google Drive di README).

### 2. Interpolasi video 2x

```bash
python3 inference_video.py --exp=1 --video=video.mp4
# hasil: video_2X_xxfps.mp4
```

### 3. Interpolasi 4x dan slow-motion 60fps

```bash
python3 inference_video.py --exp=2 --video=video.mp4
python3 inference_video.py --exp=2 --video=video.mp4 --fps=60
# catatan: audio dihapus pada output slow-mo
```

### 4. Video resolusi tinggi (4K) — turunkan skala proses

```bash
python3 inference_video.py --exp=1 --video=video.mp4 --scale=0.5
# kalau muncul pola aneh, coba --scale=2.0
```

### 5. Dari urutan gambar PNG

```bash
python3 inference_video.py --exp=2 --img=input/
# input/0.png ... input/612.png (nama file harus angka)
```

### 6. Interpolasi 2 gambar → 16 frame

```bash
python3 inference_img.py --img img0.png img1.png --exp=4
# 2^4 = 16x; gabungkan jadi mp4:
ffmpeg -r 10 -f image2 -i output/img%d.png -s 448x256 -c:v libx264 -pix_fmt yuv420p output/slomo.mp4
```

### 7. Via Docker

```bash
docker build -t rife -f docker/Dockerfile .
docker run --rm -it -v $PWD:/host rife:latest inference_video --exp=1 --video=untitled.mp4 --output=untitled_rife.mp4
```

## Catatan buat pengguna

- **Butuh GPU + model terpisah.** Model pre-trained (`.pkl`) diunduh dari Google Drive/Baidu ke `train_log/` — jangan unduh dulu sampai mau dipakai. Di VM ini tanpa GPU, RIFE hanya realistis untuk klip sangat pendek; untuk produksi pakai mesin ber-GPU atau aplikasi jadi (FlowFrames / RIFE-App / Squirrel-RIFE).
- **Hanya untuk segmen pendek.** Interpolasi seluruh VOD boros dan tidak perlu — potong dulu momennya (mis. 3–10 detik), baru RIFE.
- **Audio hilang di slow-mo.** `inference_video.py --fps=60` menghapus audio; gabungkan lagi audio asli (atau musik) dengan FFmpeg setelahnya.
- **Hati-hati artefak.** Gerakan sangat cepat, oklusi, atau teks yang bergerak bisa menghasilkan frame "hantu"/warp. Selalu tonton hasil sebelum posting; kalau artefak parah, turunkan `--scale` atau kurangi `--exp`.
- **Model anime:** untuk konten anime/game bergaya anime, pakai model v4.7–v4.10 yang dioptimasi untuk anime.
- **Paper:** Huang et al., "Real-Time Intermediate Flow Estimation for Video Frame Interpolation", ECCV 2022.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (repo TIDAK ter-clone — terblokir pemeriksaan risiko eksekusi). Tidak ada paket PyPI — RIFE hanya berupa kode repo (interpolasi frame, model .pth dari release GitHub). Belum diuji sama sekali; kalau pengguna butuh slow-motion/interpolasi, clone repo + unduh model RIFE v4.x dulu.

## Status verifikasi di VM ini (2026-11-24)

- **Upstream masih hidup** (cek read-only via GitHub API, 24 Nov 2026): `hzwer/ECCV2022-RIFE`, 5.722 star, push terakhir 2025-09-10, tidak diarsipkan.
- **Lokal tetap docs-only:** folder ini masih hanya berisi `SKILL.md` + `skill.yaml` — repo BELUM di-clone (sesuai tugas: jangan clone ulang/instal model besar di batch ini).
- **Model tidak diunduh** — sesuai instruksi tugas. Untuk pemakaian nyata tetap butuh: clone repo + `pip install -r requirements.txt` + unduh model `.pth` (HD/v4.x) + GPU (di VM tanpa GPU hanya realistis untuk klip sangat pendek).
