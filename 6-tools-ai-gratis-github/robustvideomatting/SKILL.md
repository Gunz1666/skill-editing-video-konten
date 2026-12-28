# RobustVideoMatting (RVM)

Hapus/ganti background video orang tanpa green screen. Model recurrent,
jadi alpha antar-frame lebih stabil daripada matting per-frame.
Dicek 24 Des 2026. Gratis Rp0, tanpa API key, tanpa pembayaran.

## Status

**Code-only. Belum terinstall, belum pernah dijalankan di VM ini.**
Repo sudah di-clone dangkal (`--depth 1`) untuk dibaca. Tidak ada bobot
model yang diunduh, tidak ada dependency yang diinstall, tidak ada kode
repo yang diimpor/dijalankan (hasil clone ditandai risiko eksekusi oleh
sistem, jadi berhenti di baca teks; lanjut menjalankan perlu izin eksplisit).

- Sumber: https://github.com/PeterL1n/RobustVideoMatting (repo resmi paper
  "Robust High-Resolution Video Matting with Temporal Guidance", WACV 2022)
- Lisensi: **GPL-3.0** (copyleft kuat. Pakai sebagai alat terpisah/subprocess;
  jangan gabungkan kodenya ke produk closed-source. Redistribusi turunan
  harus ikut GPL-3.0)
- Commit ter-clone: `53d74c6826735f01f4406b5ca9075eee27bec094`
  (2023-03-13, branch `master`)
- Path: `~/workspace/custom-skills/6-tools-ai-gratis-github/robustvideomatting/RobustVideoMatting`
- Ukuran clone di disk: 9,2 MB. Ukuran repo menurut GitHub API: 9.193 KB

## Cek sumber/keamanan (24 Des 2026, GitHub API + baca teks)

- Repo ada, tidak diarsipkan. 9.739 stars, 1.211 forks, 128 open issues.
- Push terakhir (semua branch): 2024-04-02. HEAD `master` sendiri dari
  2023-03-13. Artinya proyek lama dan praktis tidak aktif lagi; bug baru
  kemungkinan tidak diperbaiki upstream.
- Tidak ada `setup.py`/`pyproject.toml`/hook install di root. Isi root:
  `model/`, `inference.py`, `inference_utils.py`, `hubconf.py`, `train.py`,
  `dataset/`, `evaluation/`, `documentation/`, dua file requirements.
- `hubconf.py` (dibaca, tidak dijalankan): hanya mengunduh bobot dari
  release resmi repo yang sama saat fungsi TorchHub dipanggil. Tidak ada
  URL pihak ketiga di file yang diperiksa.
- Ini bukan audit penuh seluruh kode. Yang diperiksa: metadata API,
  README, `documentation/inference.md`, `hubconf.py`, kedua requirements,
  daftar file root.

## Model dan ukuran persis (release v1.0.0, 2021-09-17, dari GitHub API)

Modelnya kecil, bukan multi-GB. Belum diunduh satu pun.

| File | Byte | Kira-kira |
|---|---|---|
| `rvm_mobilenetv3.pth` (PyTorch, rekomendasi utama) | 15.217.721 | 14,5 MiB |
| `rvm_mobilenetv3_fp32.onnx` | 14.975.696 | 14,3 MiB |
| `rvm_mobilenetv3_fp16.onnx` | 7.503.483 | 7,2 MiB |
| `rvm_mobilenetv3_fp32.torchscript` | 15.501.891 | 14,8 MiB |
| `rvm_resnet50.pth` (varian besar) | 107.905.875 | 102,9 MiB |
| `rvm_resnet50_fp32.onnx` | 107.479.165 | 102,5 MiB |
| `rvm_resnet50_fp16.onnx` | 53.752.431 | 51,3 MiB |

MobileNetv3 direkomendasikan README untuk kebanyakan kasus; ResNet50
sedikit lebih bagus tapi jauh lebih berat.

## Syarat jalan

- Requirements inference resmi (pin lama): `torch==1.9.0`,
  `torchvision==0.10.0`, `av==8.0.3`, `tqdm==4.61.1`, `pims==0.5`.
  Pin setua itu praktis tidak cocok dengan Python 3.12 di VM ini;
  jangan install apa adanya. Torch juga belum ada di VM.
- GPU tidak wajib secara konsep: converter menerima device CPU atau CUDA,
  dan model ONNX disebut teruji di ONNX Runtime backend CPU dan CUDA.
  Angka kecepatan README semua GPU (mis. GTX 1080 Ti FP32: HD 104 FPS,
  4K 74 FPS). Kecepatan CPU tidak dijanjikan upstream; di VM CPU 4 core,
  RAM 7,8 GB yang sedang ketat, anggap lambat untuk video panjang/HD.
- `downsample_ratio` mengatur beban: patokan upstream 720p portrait 0,375,
  1080p portrait 0,25, 4K portrait 0,125; full-body lebih tinggi.
- Frame harus diproses berurutan dan recurrent state didaur ulang antar
  frame; memproses frame lepas-lepas membuang keunggulan model ini.

## Cara pakai (setelah ada izin menjalankan + dependency beres)

1. Jalur paling ringan yang masuk akal untuk VM ini: ONNX MobileNetv3
   fp32 (~14,3 MiB) + `onnxruntime` CPU di venv terpisah, frame dibaca
   pakai ffmpeg/OpenCV yang sudah ada. Ini rencana, belum terbukti jalan.
2. Jalur PyTorch resmi: install torch versi modern yang cocok Python 3.12
   (bukan pin 1.9.0), unduh `rvm_mobilenetv3.pth` dari release v1.0.0,
   lalu pakai converter bawaan repo (`inference.py`, argumen variant,
   checkpoint, device, input-source, output-composition/alpha/foreground,
   downsample-ratio, seq-chunk). Detail argumen ada di
   `documentation/inference.md` di dalam repo.
3. Output yang bisa dihasilkan: video komposit (background baru),
   video alpha mentah, video foreground mentah, atau PNG sequence.
4. Alternatif tanpa install lokal: demo webcam resmi di browser dan
   Colab demo resmi (link di README repo). Kuota gratis Colab berubah-ubah,
   cek dulu sebelum mengandalkan.

## Batas jujur

- Khusus matting orang. Bukan penghapus background objek umum.
- Belum ada bukti jalan di VM ini: tidak ada install, impor, atau run.
  Verifikasi yang sudah dilakukan hanya metadata GitHub API, clone
  dangkal, dan baca README/dokumentasi/requirements/hubconf/daftar file.
- Proyek tidak aktif sejak 2024; kompatibilitas dependency modern belum
  teruji di sini.
- GPL-3.0: perhatikan copyleft sebelum memakai untuk produk komersial
  tertutup atau membundel bobot/kodenya ke rilis lain.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED + VERIFIED (ONNX CPU)**. venv `venv/` 182 MB, model `models/rvm_mobilenetv3_fp32.onnx` 15 MB, total folder 205 MB.
- onnxruntime 1.32.0, numpy 2.5.5. Smoke test 3 frame 256x256 recurrent jalan 0,18 detik, output fgr (1,3,256,256) dan pha (1,1,256,256).
- Jalankan lewat script ONNX sendiri: inputs src/r1i-r4i/downsample_ratio, outputs fgr/pha/r1o-r4o, state didaur ulang antar frame berurutan.
