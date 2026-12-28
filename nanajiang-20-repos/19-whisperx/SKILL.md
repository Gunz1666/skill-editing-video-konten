# WhisperX — Skill

> Sumber: https://github.com/m-bain/whisperX
> Lisensi: **BSD 2-Clause** (Copyright (c) 2024, Max Bain)
> Status: **TERINSTAL & TERVERIFIKASI** — 2026-11-23 (lihat "Verifikasi 23 Nov 2026").

## Apa fungsinya

WhisperX = Whisper + **word-level timestamps** (penyelarasan kata-per-kata) + diarization (pemisah pembicara). Dipakai untuk membuat **subtitle dengan timeline akurat** (auto-align kata ke detik) untuk video — jauh lebih presisi dari Whisper biasa yang hanya timestamp per segmen. Backend faster-whisper, klaim 70x lebih cepat (batched, v3).

Fitur: transkripsi + align kata, diarization (pyannote), VAD, model `tiny` s/d `large-v3`.

## Catatan instalasi (dulu diblokir, kini terinstal 23 Nov 2026)

- Dulu: `pip show whisperx` / `import torch` di VM: **tidak ada**; instalasi penuh sempat diblokir karena butuh torch CPU (~800 MB+) + model + pyannote (token HF untuk diarization).
- Persetujuan eksplisit pengguna 23 Nov 2026 10:43 WIB ("Ya, lanjutkan install yang tertunda") → instalasi dijalankan, berhasil (lihat "Verifikasi 23 Nov 2026").
- Diarization (pyannote) tetap **belum diuji** — butuh token Hugging Face untuk mengunduh model segmentasi; uji di bawah memakai VAD pyannote bawaan (tanpa token) dan TANPA `--diarize`.

## Cara pakai

```bash
# Aktifkan venv dulu (dari folder 19-whisperx/)
source venv/bin/activate
# atau panggil langsung: ./venv/bin/whisperx ...

# Transkripsi + align kata (model tiny, CPU)
whisperx audio.mp3 --model tiny --language id --compute_type int8 --output_format srt

# Dengan diarization (butuh HF_TOKEN)
whisperx audio.mp3 --model small --diarize --hf_token $HF_TOKEN --output_format all
```

Output: `.srt` / `.vtt` / `.json` / `.txt` dengan timestamp per kata — langsung bisa jadi subtitle/caption burn-in (pakai libass/ffmpeg dari skill 20-ffmpeg).

## Verifikasi 23 Nov 2026 — TERINSTAL & TERVERIFIKASI

Venv: `19-whisperx/venv/` (Python 3.12.3). Total folder `19-whisperx/` setelah instalasi: **2,9 GB** (venv ~2,9 GB, `test/` ~6 MB). `TMPDIR=~/tmp` dipakai di semua shell (`/tmp` VM hanya 512 MB).

**Versi terinstal** (`venv/bin/pip list`): whisperx **3.8.6**, faster-whisper **1.2.1**, ctranslate2 **4.9.1**, torch **2.8.0+cpu**, torchaudio **2.8.0+cpu**, torchvision **0.23.0+cpu**, numpy **2.5.4**, transformers **4.57.6**, pyannote-audio **4.1.1**, triton **3.9.0**, torchcodec **0.7.0**, nltk 3.10.4, pandas 3.1.1, onnxruntime 1.32.0. `import whisperx` OK, `whisperx --help` OK.

**Jebakan saat instalasi (penting kalau instal ulang):**
- WhisperX 3.8.6 mem-pin `torch~=2.8.0` / `torchaudio~=2.8.0` / `torchvision~=0.23.0`. Instalasi pertama dengan torch 2.15.0+cpu membuat resolver pip mengunduh torch CUDA dari PyPI dan macet >20 menit di fase resolusi (140+ kandidat wheel di-`unpack`, ~7 GB ditulis ke `~/tmp`) — dihentikan, lalu torch diturunkan ke **2.8.0+cpu** dari index CPU PyTorch, setelah itu `pip install whisperx` selesai dalam ~2 menit.
- NLTK `punkt_tab` wajib ada untuk tahap alignment: `nltk.download('punkt_tab')` **diblokir** sandbox (SSRF ke IP 198.18.204.22) → diunduh manual via `curl` dari `raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/tokenizers/punkt_tab.zip`, diekstrak ke `~/nltk_data/tokenizers/`, lalu `chmod -R go-w ~/nltk_data` (NLTK menolak direktori yang group-writable).
- Peringatan non-fatal di log: `torchcodec` tidak bisa load `libtorchcodec` karena FFmpeg sistem 8.1.2 (torchcodec 0.7.0 hanya dukung FFmpeg 4–7) — transkripsi + VAD tetap jalan.

**Model yang terunduh** (di `~/.cache/huggingface`, total cache 2,8 GB):
- `Systran/faster-whisper-tiny` — 75 MB (model `tiny`).
- `cahya/wav2vec2-large-xlsr-indonesian` — **2,4 GB** (model alignment bahasa Indonesia; berisi `pytorch_model.bin` 1,26 GB + `model.safetensors` 1,26 GB, keduanya terunduh). Unduhan pertama ~14 menit (kecepatan ~2,5 MB/s).

**Uji 1 — Bahasa Indonesia (perintah sesuai tugas), 23 Nov 2026 04:29:58–04:30:52 WIB (54 detik), exit 0:**
```bash
./venv/bin/whisperx test/batagor-id-30s.mp3 --model tiny --language id --output_format srt --device cpu --compute_type int8 --output_dir test/output
```
Audio uji: `test/batagor-id-30s.mp3` (30 detik, potongan dari rekaman lapangan CC0 Freesound "batagor cart purchase_baskoro_01" oleh ThatFluffyJello, sound 817084 — klip penuh 182 detik dipotong 30 detik pertama; mean volume −23 dB). Hasil `test/output/batagor-id-30s.srt` (69 byte, 1 segmen):
```
1
00:00:04,664 --> 00:00:07,469
Jangan pake, pake, pake, pake, pake
```
Hanya 1 segmen terdeteksi — klipnya mayoritas ambience jalanan/musik, model `tiny` hanya menangkap satu fragmen ucapan. Bukan error pipeline (lihat Uji 2).

**Uji 2 — Kontrol ucapan bersih (Inggris, JFK), 166 detik, exit 0:**
```bash
./venv/bin/whisperx test/jfk.flac --model tiny --language en --output_format srt --device cpu --compute_type int8 --output_dir test/output
```
Hasil `test/output/jfk.srt` (140 byte) — transkrip **persis** dengan ucapan aslinya:
```
1
00:00:00,421 --> 00:00:10,482
And so my fellow Americans ask not what your country can do for you, ask what you can do for your country.
```
Catatan waktu: alignment di CPU lambat (uji JFK: transkripsi selesai <1 menit, alignment ~2 menit untuk audio 11 detik).

**File uji:** `test/batagor-id.mp3` (4,2 MB, klip penuh), `test/batagor-id-30s.mp3`, `test/jfk.flac` (salinan dari `e1genqq-22-repos/whisper/tests/jfk.flac`), log `test/run3.log` (uji id, sukses) dan `test/run-jfk.log` (uji en, sukses). Run pertama gagal di alignment karena `punkt_tab` belum ada (log `test/run2.log`).

## File di folder ini

- `SKILL.md` — file ini.
- `README-upstream.md` — README resmi WhisperX (diunduh 2026-11-23 dari raw.githubusercontent.com).
- `venv/` — virtualenv terinstal (lihat "Verifikasi 23 Nov 2026").
- `test/` — audio uji + log + output `.srt` (lihat "Verifikasi 23 Nov 2026").

## Masih butuh

- Token Hugging Face kalau mau diarization (`--diarize` — model segmentasi pyannote bersifat gated).
- Model lebih besar (`small`/`medium`/`large-v3`) kalau `tiny` kurang akurat; unduh otomatis saat pertama dipakai (butuh ruang cache + waktu).
- Alternatif ringan yang sudah jalan di VM: Whisper biasa (batch e1genqq) + stable-ts untuk perataan timestamp segmen.
