# Video HD Conversion — Skill

Mengubah video resolusi rendah (mis. rekaman layar HP 480x800) menjadi HD yang tajam dan bersih, dengan ffmpeg (cepat) atau Real-ESRGAN frame-by-frame (kualitas terbaik, lambat). Dipelajari 2026-11-22 atas permintaan pengguna ("plajri convert video ke HD").

## Aturan jujur (penting)

- **Upscaling TIDAK bisa menciptakan detail yang tidak ada di sumber.** Video 480p yang di-upscale ke 720p/1080p akan terlihat lebih tajam dan bersih, tapi tidak akan setajam rekaman asli 1080p. Kalau mau HD asli, rekam dengan resolusi lebih tinggi sejak awal.
- Selalu verifikasi hasil dengan melihat frame (awal, tengah, akhir) sebelum diserahkan.

## Metode 1 — ffmpeg (cepat, cukup untuk rekaman layar)

Rantai filter standar: `scale` (lanczos) + `unsharp` + optional `hqdn3d` (denoise). Lanczos adalah algoritma scaling terbaik untuk upscale.

```bash
# Upscale 480p -> 720p lebar, jaga aspek rasio (tinggi -2 = hitung otomatis, genap)
ffmpeg -i input.mp4 -vf "scale=720:-2:flags=lanczos,unsharp=5:5:0.5:5:5:0.0" \
-c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy output.mp4
```

- `scale=720:-2:flags=lanczos` — upscale ke lebar 720, tinggi mengikuti aspek rasio. Untuk 1080p: `scale=1920:-2:flags=lanczos`.
- `unsharp=5:5:0.5:5:5:0.0` — penajaman ringan (luma 0.5). Nilai lebih besar (1.0–1.5) lebih tajam tapi bisa menimbulkan halo/noise.
- `-crf 18` — kualitas tinggi (semakin kecil semakin bagus; 18–20 untuk HD). `-preset slow` = kompresi lebih efisien, lebih lambat.
- `-c:a copy` — audio disalin tanpa re-encode (tidak turun kualitas).
- **Denoise dulu kalau videonya noisy** (sebelum sharpen): `hqdn3d=4:3:6:4.5` (luma_spatial:chroma_spatial:luma_temporal:chroma_temporal). Versi ringan: `hqdn3d=2:1.5:3:2.5`.
- Rantai lengkap (denoise + upscale + sharpen):
`ffmpeg -i input.mp4 -vf "hqdn3d=2:1.5:3:2.5,scale=720:-2:flags=lanczos,unsharp=5:5:0.5:5:5:0.0" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy output.mp4`

## Metode 2 — Real-ESRGAN frame-by-frame (kualitas terbaik)

AI super-resolution per frame. Hasil lebih tajam dari lanczos, tapi SANGAT lambat di CPU (VM ini tanpa GPU). Cocok untuk klip pendek (beberapa detik) atau saat kualitas adalah prioritas utama.

Alur standar (dari riset): ekstrak semua frame ke PNG → upscale tiap frame dengan Real-ESRGAN → gabungkan kembali + audio asli.

```bash
# 1. Ekstrak frame (lossless PNG)
mkdir frames frames_4x
ffmpeg -i input.mp4 -qscale:v 1 -qmin 1 -qmax 1 -vsync 0 frames/%08d.png

# 2. Upscale tiap frame (pakai venv Real-ESRGAN yang sudah ada di VM ini)
#.venv-realesrgan di ~/workspace/custom-skills/e1genqq-22-repos/.venv-realesrgan
# weights: ~/workspace/custom-skills/e1genqq-22-repos/models/RealESRGAN_x4plus.pth (67 MB)
# Catatan: x4plus 4x lipat; untuk video, model realesr-animevideov3 lebih cepat & cocok untuk video.
# (ncnn-vulkan prebuilt adalah cara tercepat kalau tersedia; di VM ini pakai venv Python.)

# 3. Gabungkan kembali + audio asli (fps harus sama dengan sumber)
ffmpeg -framerate <fps_sumber> -i frames_4x/%08d.png -i input.mp4 \
-map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
-c:a copy -movflags +faststart output_4x.mp4
```

- Perkiraan waktu CPU: Real-ESRGAN x4plus di CPU ~beberapa detik PER FRAME (480x800). Video 58 detik @24fps = ~1400 frame = berjam-jam. **Jangan pakai metode ini untuk video panjang di VM CPU.** Pakai Metode 1, atau potong klip pendek dulu.
- Model `realesr-animevideov3` dibuat khusus untuk frame video (lebih cepat, lebih konsisten antar-frame).

## Bersihkan rekaman layar (crop + hapus elemen)

Rekaman layar HP biasanya membawa status bar (sinyal/jam/baterai) di atas dan tombol HP / address bar browser di bawah. Potong dengan `crop` (format `crop=w:h:x:y`).

Contoh nyata (rekaman Mra News 480x800, 2026-11-22):
- Status bar atas ~30px, toolbar browser + tombol HP bawah ~70px → `crop=480:700:0:30`
- Lalu upscale: `crop=480:700:0:30,scale=720:1050:flags=lanczos,unsharp=5:5:0.5:5:5:0.0`
- Hasil: 720x1050, 57,8 detik, tajam, tanpa status bar & tombol HP. File: `~/workspace/your_files/mra-news-edit/mra-news-rekaman-hd-bersih.mp4`

### Menghapus badge/watermark yang menempel (mis. "Powered by Netlify")

Badge yang posisinya TETAP di layar (fixed) bisa ditutup dengan kotak warna background memakai `drawbox` (setelah `crop`, sebelum `scale`).

- Ukur dulu posisi badge dengan zoom: ekstrak region-nya dan lihat (contoh: badge di x=284–406, y=679–706 pada frame 480x800).
- Tutup dengan kotak warna background situs (`#0b0b0e` untuk Mra News):
`drawbox=x=280:y=645:w=130:h=35:color=0x0b0b0e:t=fill`
- **Pelajaran (2026-11-22):** kotak pertama terlalu besar (x=270:y=635:w=210:h=65) dan memotong tombol "Story TikTok" di footer saat halaman di-scroll ke bawah. Kotak harus PAS menutupi badge saja (beri margin ~4px), dan posisinya harus di bawah elemen lain yang bisa muncul di area yang sama. Selalu cek frame di beberapa titik waktu (awal, tengah, akhir) setelah render.
- Alternatif: filter `delogo` (blur area) — tapi meninggalkan bercak blur; drawbox warna background lebih bersih untuk background gelap.

## Verifikasi (wajib sebelum serah)

```bash
ffprobe -v error -show_entries stream=codec_name,width,height -show_entries format=duration,size \
-of default=noprint_wrappers=1 output.mp4
# + ekstrak frame di t=1, t=tengah, t=akhir dan LIHAT: tajam? ada elemen yang terpotong?
ffmpeg -y -v error -ss 30 -i output.mp4 -frames:v 1 check_30.png
```

## Catatan VM

- ffmpeg tersedia; `libx264`, `lanczos`, `unsharp`, `hqdn3d`, `drawbox`, `crop` semua didukung.
- Real-ESRGAN: venv `.venv-realesrgan` + weights x4plus sudah ada (lihat Metode 2). Torch CPU 2.4.1 di venv itu; JANGAN install ke venv utama (merusak pairing torch 2.8.0).
- /tmp hanya 512 MB — frame PNG diekstrak ke folder di home, bukan /tmp.
- Saat kirim ulang file revisi, SELALU pakai nama file BARU (aplikasi HP pengguna menyimpan cache berdasarkan nama file).

## Sumber

- FFmpeg upscale (lanczos, hqdn3d, unsharp, CRF): https://apidog.com/blog/upscale-enhance-video-quality-ffmpeg/ dan https://wavespeed.ai/blog/posts/blog-how-to-upscale-enhance-video-quality-ffmpeg/
- Real-ESRGAN video frame pipeline: https://huggingface.co/blog/Jacob123222/ai-video-upscaling-with-real-esrgan-and-ffmpeg-a-m dan https://skillmd.com/skills/damionrashford/media-upscale
