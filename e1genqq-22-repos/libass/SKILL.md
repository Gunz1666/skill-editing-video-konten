# libass

## Apa ini

libass adalah **library C portabel untuk me-render subtitle ASS/SSA**
(Advanced Substation Alpha) ke dalam gambar video. Kompatibel dengan
VSFilter — artinya semua styling ASS (font, warna, posisi, efek karaoke,
animasi `\move`, `\fad`, blur, outline) dirender sesuai standar Aegisub.

Ini bukan aplikasi yang dipakai langsung, melainkan **library yang dipakai
oleh FFmpeg, mpv, VLC, dan tool video lain** untuk membakar (burn-in)
subtitle ke video. Kalau FFmpeg di VM ini dibangun dengan `--enable-libass`,
filter `ass`/`subtitles` sudah memakai libass.

## Kapan dipakai

- Membakar caption ASS hasil pysubs2 ke klip Reels/TikTok — supaya caption
  tampil persis seperti styling yang dibuat (font tebal, warna, posisi bawah,
  efek kata-per-kata), bukan subtitle polos.
- Render subtitle di pemutar video / pipeline transcoding (mpv, FFmpeg).
- Tahap **caption** pada pipeline pengguna: pysubs2 (buat ASS) → FFmpeg +
  libass (burn-in ke klip final).

## Cara pakai minimal

Tidak ada CLI — dipakai lewat FFmpeg:

```bash
# Cek apakah FFmpeg punya libass:
ffmpeg -filters 2>/dev/null | grep -E "ass|subtitles"

# Bakar subtitle ASS (dengan styling penuh) ke video:
ffmpeg -i klip.mp4 -vf "ass=caption.ass" -c:a copy klip_caption.mp4

# Bakar subtitle SRT (gaya default, tanpa styling ASS):
ffmpeg -i klip.mp4 -vf "subtitles=caption.srt" -c:a copy klip_caption.mp4

# Subtitle dari file video (stream subtitle internal) + atur ukuran font:
ffmpeg -i klip.mkv -vf "subtitles=klip.mkv:force_style='Fontsize=24,PrimaryColour=&H00FFFFFF'" \
  -c:a copy klip_caption.mp4
```

### Build dari source (kalau FFmpeg belum punya libass)

```bash
# Dependensi: freetype, fontconfig, fribidi, harfbuzz
meson setup build && meson compile -C build && sudo meson install -C build
# atau Autotools:
./autogen.sh && ./configure && make && sudo make install
```

## Catatan buat pengguna

- **Jangan install libass sendirian** — yang penting FFmpeg-nya sudah
  dikompilasi dengan libass. Cek dulu dengan `ffmpeg -filters | grep ass`.
  Kalau belum ada, baru build libass lalu build ulang FFmpeg.
- Pasangan wajib: **pysubs2** (membuat/mengedit file ASS) + **libass via
  FFmpeg** (me-render ASS itu ke video). Tanpa libass, styling ASS (warna,
  posisi, efek) tidak akan tampil di video hasil burn-in.
- Format ASS yang didukung: tag override Aegisub (`\pos`, `\move`, `\fad`,
  `\be`, `\bord`, `\shad`, karaoke `\k`), lihat panduan format ASS di wiki
  repo: https://github.com/libass/libass/wiki/ASS-File-Format-Guide
- Versi di repo ini: **0.17.5** (rilis 2026-06-24, menurut README).
- Belum di-install/di-build di VM ini — perintah di atas dari README upstream.

## Sumber

- Repo: https://github.com/libass/libass
- Rilis: https://github.com/libass/libass/releases
- Panduan format ASS: https://github.com/libass/libass/wiki/ASS-File-Format-Guide

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL (via sistem) & TERVERIFIKASI lewat ffmpeg — libass adalah library C untuk render subtitle; filter `subtitles` ffmpeg memakainya dan burn-in caption terverifikasi jalan (`test-media/sumber-vertikal-caption.mp4`, `pipeline/output/hasil-vertikal.mp4`). Clone repo 1,6 MB hanya untuk dokumentasi; tidak perlu build dari source karena ffmpeg sistem sudah membawa libass.
