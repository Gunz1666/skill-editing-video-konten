# Real-ESRGAN — SKILL

> Super-resolution & restorasi gambar/video praktis: naikkan resolusi dan bersihkan artefak kompresi/noise dari klip beresolusi rendah — termasuk model khusus anime.

- **Sumber:** https://github.com/xinntao/Real-ESRGAN
- **Versi di folder ini:** tidak terbaca — clone tertunda (lihat status di bawah)
- **Lisensi:** BSD-3-Clause
- **Bahasa:** Python (Python ≥ 3.7, PyTorch ≥ 1.7)
- **Dipakai di postingan:** @e1genqq — "GTA 6 clips studio in 22 repos"

## ⚠️ Status clone

**Repo belum ter-clone ke folder ini.** Clone tidak sempat dimulai karena sistem memunculkan execution-risk check saat proses clone grup ini masih berjalan. Folder ini untuk sementara hanya berisi `SKILL.md` dan `skill.yaml` (dokumentasi dari README GitHub).

Untuk melengkapi nanti (setelah ada persetujuan lanjut): hapus dulu folder stub ini, lalu jalankan `git clone --depth 1 https://github.com/xinntao/Real-ESRGAN Real-ESRGAN` dan hapus `.git` di dalamnya.

## Apa fungsinya

Real-ESRGAN (Tencent ARC Lab, paper ICCVW 2021) adalah pengembangan ESRGAN untuk restorasi dunia nyata — dilatih dengan data sintetis murni:

- **Super-resolution gambar/video** — upscale 2x/3x/4x (atau skala bebas via `--outscale`) dengan detail yang dipertajam, bukan sekadar resize.
- **Restorasi blind** — membersihkan noise, blur, dan artefak kompresi JPEG dari gambar/video "nyata" yang kualitasnya sudah rusak.
- **Model-model bawaan:**
  - `RealESRGAN_x4plus` — umum, untuk foto/scene nyata (rilis model v0.1.0)
  - `RealESRGAN_x4plus_anime_6B` — anime/ilustrasi, model kecil (rilis model v0.2.2.4)
  - `realesr-general-x4v3` — model mungil untuk scene umum, ada opsi `-dn` (denoising strength)
  - `RealESRGAN AnimeVideo-v3` — model kecil khusus video anime
  - `RealESRGAN_x2plus` — upscale 2x
- **Face enhancement** — integrasi GFPGAN via `--face_enhance` untuk mempertajam wajah.
- **Fitur inference** — tile processing (hemat VRAM), gambar alpha channel, grayscale, 16-bit.
- **Dukungan video** — `inference_realesrgan_video.py` untuk upscale video frame demi frame.
- **Portable NCNN** — executable Windows/Linux/MacOS (Real-ESRGAN-ncnn-vulkan) tanpa perlu CUDA/PyTorch.
- **Proyek terkait:** GFPGAN (restorasi wajah), BasicSR (toolbox restorasi), facexlib.

## Kapan dipakai (pipeline pengguna)

Pipeline editing otomatis **VOD → cari reaksi → potong → punch in → caption → kirim**:

| Tahap | Peran Real-ESRGAN |
|---|---|
| Punch in | **Ini peran utamanya.** Punch-in = crop lalu zoom; zoom memperbesar artefak dan membuat gambar pecah. Upscale hasil crop dengan Real-ESRGAN sebelum encode supaya zoom tetap tajam |
| Kualitas sumber | VOD/klip lama beresolusi rendah atau terkompresi berat → upscale + denoise sebelum dipotong |
| Thumbnail/cover | Upscale frame pilihan untuk cover Reels/TikTok yang tajam |
| Wajah | `--face_enhance` (GFPGAN) untuk close-up wajah yang tajam di klip reaksi |

Urutan yang benar: **potong → punch in (crop) → upscale crop-nya saja → encode**. Jangan upscale seluruh VOD dulu — boros waktu dan VRAM.

## Cara pakai minimal

### 1. Instal (Python — butuh PyTorch + BasicSR)

```bash
pip install basicsr
pip install facexlib   # untuk face enhancement
pip install gfpgan     # untuk face enhancement
pip install -r requirements.txt
python setup.py develop
```

### 2. Upscale gambar umum (4x + face enhance)

```bash
# unduh dulu modelnya ke folder weights/
wget https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth -P weights

python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs --face_enhance
# hasil di folder results/
```

### 3. Upscale gambar anime

```bash
wget https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth -P weights
python inference_realesrgan.py -n RealESRGAN_x4plus_anime_6B -i inputs
```

### 4. Skala bebas (mis. 3.5x) dan tile untuk hemat VRAM

```bash
python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs --outscale 3.5 --face_enhance -t 400
```

### 5. Upscale video

```bash
python inference_realesrgan_video.py -i input.mp4 -o output.mp4 -n RealESRGAN_x4plus
```

### 6. Portable NCNN (tanpa PyTorch/CUDA)

```bash
./realesrgan-ncnn-vulkan.exe -i input.jpg -o output.png -n realesrgan-x4plus
# model lain: -n realesrnet-x4plus | realesrgan-x4plus-anime | realesr-animevideov3
```

## Catatan buat pengguna

- **JANGAN unduh model dulu.** Model `.pth` diunduh terpisah dari repo (puluhan–ratusan MB per model) — unduh hanya saat mau dipakai, dan hanya model yang dibutuhkan (`RealESRGAN_x4plus` untuk umum, `AnimeVideo-v3` untuk konten anime).
- **Butuh GPU untuk video.** Upscale video frame demi frame di CPU sangat lambat; di VM ini (tanpa GPU) hanya cocok untuk gambar/thumbnail atau klip sangat pendek. Untuk video panjang, jalankan di mesin ber-GPU atau pakai executable NCNN (Vulkan, bisa jalan di GPU Intel/AMD/Nvidia).
- **Upscale ≠ tambah detail asli.** Model "mengarang" detail yang masuk akal — untuk wajah, selalu cek hasil `--face_enhance`, kadang wajah jadi terlihat "plastik"/berubah.
- **Tile bisa bikin garis sambungan** — kalau hasil upscale ada blok yang tidak konsisten, naikkan ukuran tile (`-t`) atau matikan tile bila VRAM cukup.
- **Alternatif ringan:** untuk kebutuhan cepat, executable NCNN atau GUI seperti Upscayl / Waifu2x-Extension-GUI lebih praktis daripada script Python.
- **Paper:** Wang et al., "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data", ICCVW 2021.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI (venv terpisah) — realesrgan 0.3.0 di `.venv-realesrgan` (torch 2.4.1+cpu, torchvision 0.19.1+cpu). Model RealESRGAN_x4plus.pth (67 MB, di models/). Uji: gambar 320×180 → 1280×720, tersimpan `test-media/esrgan/kecil-x4.jpg`. PERINGATAN: JANGAN instal di venv utama — `pip install realesrgan` menaikkan torch ke 2.15.0 CUDA dan merusak torchaudio/df/stable_whisper/pyannote (sudah dipulihkan ke torch 2.8.0+cpu). basicsr 1.4.2 juga tidak cocok dengan torchvision ≥0.17 (modul `functional_tensor` dihapus) — di venv terpisah diatasi dengan shim lokal `torchvision/transforms/functional_tensor.py` yang me-re-export `rgb_to_grayscale` dari functional publik.
