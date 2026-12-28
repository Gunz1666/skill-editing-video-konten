# pysubs2

## Apa ini

pysubs2 adalah library Python untuk **membaca, mengedit, dan menulis file
subtitle**. Format intinya SubStation Alpha (ASS — format native Aegisub),
tapi juga mendukung SubRip (SRT), MicroDVD, MPL2, TMP, WebVTT, TTML, SAMI,
dan caption hasil OpenAI Whisper. Semua format diubah ke representasi berbasis
ASS di dalam library, sehingga styling/format bisa diproses seragam.

Library murni Python, **tanpa dependensi tambahan**. Lisensi MIT.
Dikembangkan sejak 2011 (berbasis kode Aegisub).

## Kapan dipakai

- Mengolah hasil transkripsi Whisper/stable-ts menjadi file subtitle yang
  rapi (geser waktu, gabung/pecah baris, bersih-bersih teks).
- Mengubah format subtitle: ASS → SRT, SRT → VTT, dan sebagainya.
- Mengatur **gaya caption** untuk Reels/TikTok: tambah tag ASS seperti
  `{\be1}` (blur edge), warna, posisi, ukuran font — sebelum dibakar ke video
  dengan FFmpeg + libass.
- Menggeser (retime) semua subtitle kalau audio/video dipotong atau
  dipercepat di tengah pipeline.
- Tahap **caption** pada pipeline pengguna: VOD → transkripsi → pysubs2
  (rapikan + styling) → burn-in subtitle ke klip.

## Cara pakai minimal

```bash
pip install pysubs2
```

```python
import pysubs2

subs = pysubs2.load("hasil_whisper.srt", encoding="utf-8")

# Geser semua subtitle 0,3 detik (misalnya karena intro dipotong)
subs.shift(s=0.3)

# Edit teks tiap baris — contoh: tambah efek blur edge ASS
for line in subs:
    line.text = "{\\be1}" + line.text

# Simpan sebagai ASS (untuk styling) atau SRT (universal)
subs.save("caption.ass")
subs.save("caption.srt")
```

CLI kecil untuk batch conversion & retiming (tanpa nulis Python):

```bash
pysubs2 --shift 0.3s *.srt     # geser semua file SRT 0,3 detik
pysubs2 --to srt *.ass         # konversi semua ASS ke SRT
pysubs2 --to vtt *.srt         # konversi ke WebVTT
```

## Catatan buat pengguna

- Ini **alat olah file subtitle**, bukan alat transkripsi — transkripsinya
  tetap dari Whisper/stable-ts, lalu pysubs2 yang merapikan hasilnya.
- Untuk caption gaya TikTok/Reels (kata-per-kata, warna mencolok), simpan
  sebagai **ASS** supaya styling (font, warna, posisi, efek karaoke) ikut
  tersimpan; SRT tidak menyimpan styling.
- File ASS hasil pysubs2 bisa langsung dibakar ke video dengan:
  `ffmpeg -i klip.mp4 -vf "ass=caption.ass" -c:a copy klip_caption.mp4`
  (butuh FFmpeg yang dibangun dengan libass — lihat skill libass).
- API penting: `pysubs2.load()`, `subs.shift()`, `subs.save()`,
  `subs.events` (daftar baris), tiap baris punya `.start`, `.end`, `.text`,
  `.style`. Dokumentasi lengkap: https://pysubs2.readthedocs.io
- Belum di-install/di-test di VM ini — contoh di atas dari README upstream.

## Sumber

- Repo: https://github.com/tkarabela/pysubs2
- Dokumentasi: https://pysubs2.readthedocs.io

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — pysubs2 1.9.1 (pip, venv utama). Impor OK dari site-packages (bukan dari folder clone — impor dari cwd sempat memberi false positive). Dipakai untuk baca/tulis/edit file SRT/ASS.
