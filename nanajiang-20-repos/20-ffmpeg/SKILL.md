# FFmpeg — Skill

> Sumber: https://github.com/FFmpeg/FFmpeg (repo upstream — **TIDAK di-clone**, raksasa)
> Lisensi: **LGPL v2.1+ / GPL v2+** (tergantung konfigurasi build; binary Ubuntu ini LGPL)
> Status: **TERINSTAL & TERVERIFIKASI** — binary sistem, 2026-11-23.

## Apa fungsinya

FFmpeg adalah alat standar industri untuk export & transcode video/audio: ubah format, resize/crop, potong, gabung, ekstrak audio, burn-in subtitle, tambah teks, konversi untuk TikTok/Reels (1080x1350, H.264 + AAC). Dipakai di hampir semua pipeline video pengguna (editly, pipeline e1genqq).

## Verifikasi nyata (2026-11-23, VM ini)

```bash
$ ffmpeg -version
ffmpeg version 8.1.2 Copyright (c) 2000-2026 the FFmpeg developers
$ ffprobe -version
ffprobe version 8.1.2 Copyright (c) 2007-2026 the FFmpeg developers

# Test transcode: video test 2 detik dari testsrc -> H.264
$ ffmpeg -y -f lavfi -i testsrc=duration=2:size=640x360:rate=30 \
    -c:v libx264 -pix_fmt yuv420p test-2s.mp4
# -> OK: duration=2.000000, size=17307 byte

# Test resize ke 320x180
$ ffmpeg -y -i test-2s.mp4 -vf scale=320:180 test-2s-small.mp4
# -> OK: 11561 byte
```

Encoder terverifikasi tersedia: `libx264`, `libvpx`/`libvpx-vp9`, `aac`.
Filter terverifikasi tersedia: `scale`, `drawtext`, `ass` (burn-in subtitle via libass).

File bukti di folder ini: `test-2s.mp4`, `test-2s-small.mp4`.

## Cara pakai — perintah yang paling sering dipakai

```bash
# Potong 15 detik pertama
ffmpeg -y -i input.mp4 -t 15 -c copy out.mp4

# Resize vertikal TikTok 1080x1350 + H.264/AAC
ffmpeg -y -i input.mp4 -vf scale=1080:1350 -c:v libx264 -pix_fmt yuv420p -c:a aac out.mp4

# Ekstrak audio (untuk Whisper/librosa)
ffmpeg -y -i input.mp4 -vn -ac 1 -ar 16000 audio.wav

# Burn-in subtitle SRT/ASS
ffmpeg -y -i input.mp4 -vf "subtitles=sub.srt" -c:a copy out.mp4

# Gabung potongan (daftar di list.txt)
ffmpeg -y -f concat -safe 0 -i list.txt -c copy gabung.mp4

# Info file
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 input.mp4
```

## Masih butuh

- Tidak ada. Binary sudah terinstal di sistem (`ffmpeg`/`ffprobe` di PATH). Repo upstream tidak perlu di-clone.
