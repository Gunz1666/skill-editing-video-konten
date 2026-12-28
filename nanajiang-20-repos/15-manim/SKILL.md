---
name: manim
description: Framework Python (Manim Community Edition) untuk animasi matematika — diagram, formula, dan video penjelasan ala 3Blue1Brown. Pakai saat butuh animasi penjelasan matematika/fisika yang presisi dan terprogram, bukan digambar manual.
---

# Manim — Animasi Diagram / Formula / Penjelasan

- **Sumber:** https://github.com/ManimCommunity/manim
- **Dokumentasi:** https://docs.manim.community/ (contoh: https://docs.manim.community/en/stable/examples.html)
- **Lisensi:** MIT (LICENSE upstream tersimpan di folder ini)
- **Status verifikasi:** ✅ TERINSTAL & TERVERIFIKASI 23 Nov 2026 — lihat "Verifikasi 23 Nov 2026" di bawah.

## Deskripsi

Manim Community Edition (ManimCE) adalah framework Python untuk membuat animasi matematika yang presisi — diagram, grafik, transformasi formula, dan video penjelasan bergaya 3Blue1Brown. Scene ditulis sebagai class Python, lalu di-render ke MP4/GIF. Tersedia juga image Docker resmi (`manimcommunity/manim`) dan contoh Jupyter di repo `ManimCommunity/jupyter_examples`.

## Cara pakai singkat

```bash
pip install manim
manim --version
```

```python
# contoh.py
from manim import *

class Lingkaran(Scene):
    def construct(self):
        c = Circle().set_color(BLUE)
        self.play(Create(c))
        self.wait(1)
```

```bash
manim render -qm --format=mp4 contoh.py Lingkaran
# -qm = kualitas medium; hasil di media/videos/contoh/720p30/Lingkaran.mp4
```

## Isi folder (16 KB — hanya dokumentasi)

- `README-upstream.md` — README resmi repo Manim (diambil via raw.githubusercontent.com)
- `LICENSE-upstream.md` — lisensi MIT upstream
- `SKILL.md` — file ini

## Verifikasi 23 Nov 2026 (TERINSTAL & RENDER JALAN ✅)

- **Persetujuan:** eksplisit pengguna 23 Nov 2026 10:43 WIB ("Ya, lanjutkan install yang tertunda").
- **Install:** venv di `15-manim/venv` (Python 3.12.3), `pip install --upgrade pip` → pip 26.3, `pip install "numpy>=2" manim` — sukses, ~2,8 menit. `manimpango` 0.7.1 dan `pycairo` 1.29.2 ikut ter-build dari source (wheel) tanpa error — cairo/pango sistem ternyata sudah tersedia, tidak perlu apt install.
- **Versi terverifikasi:** `manim --version` → **Manim Community v0.22.1**; `import manim` → `0.22.1`; numpy **2.5.5**.
- **Uji render:** `contoh.py` (class `Lingkaran`: `Circle` biru + `Text("Lingkaran Manim")` biasa, TANPA Tex/LaTeX), perintah `manim render -qm --format=mp4 contoh.py Lingkaran` — **BERHASIL**, waktu render **18 detik**, 3 animasi dimainkan.
- **Output:** `media/videos/contoh/720p30/Lingkaran.mp4` — **41.814 byte, durasi 3,0 detik, 1280x720, h264** (ffprobe terverifikasi).
- **LaTeX:** TIDAK dibutuhkan untuk scene tanpa `Tex`/`MathTex` — tidak diuji/diinstal.
- **File di folder:** `venv/`, `contoh.py`, `media/videos/contoh/720p30/Lingkaran.mp4`.

## Status verifikasi (sebelumnya — riwayat)

- **Repo upstream TIDAK di-clone:** ukuran repo menurut GitHub API ~48 MB — sebenarnya ringan, tapi install + render yang lebih penting daripada clone; README/docs inti sudah tersimpan di sini.
- **Manim BELUM terinstal di VM ini** (dicek 23 Nov 2026): `python3 -c "import manim"` gagal (ModuleNotFoundError), `pip show manim` tidak ditemukan, `which manim` kosong. Python 3.12.3 tersedia.
- **Install DITUNDA, bukan gagal teknis:** `pip install manim` di venv BELUM dijalankan. Saat batch ini berjalan, hasil kerja sebelumnya memicu pemberitahuan cek risiko eksekusi sistem, sehingga instalasi/pengujian kode ditunda dan butuh persetujuan eksplisit pengguna sebelum dijalankan.
- `ffmpeg` tersedia di VM (`/usr/bin/ffmpeg`) — itu dependensi render utama Manim.
- **Yang masih butuh:** (1) persetujuan pengguna untuk `pip install manim` di venv; (2) test `manim --version` + render contoh kecil; (3) LaTeX HANYA bila mau render teks/formula matematika (`Tex`/`MathTex`) — scene tanpa Tex bisa jalan tanpa LaTeX.

## Jebakan VM (catat dari batch sebelumnya)

- **numpy wajib 2.x** (Manim modern butuh numpy ≥2; jangan biarkan pip menurunkan ke 1.x).
- **`/tmp` hanya 512 MB** — selalu pakai `TMPDIR=~/tmp` (buat dulu `mkdir -p ~/tmp`) saat pip install / render.
- **umask 0007** di VM — file hasil install/render bisa tidak terbaca proses lain; cek permission bila error aneh.
- pip install sebaiknya di venv, bukan system pip (`pip 24.0`, Python 3.12.3).

## Satu kalimat

Tulis scene animasi matematika sebagai class Python lalu render dengan `manim render -qm --format=mp4 contoh.py NamaScene`.
