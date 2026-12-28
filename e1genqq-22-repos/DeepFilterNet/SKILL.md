# DeepFilterNet

## Apa ini

DeepFilterNet adalah framework **speech enhancement** (peningkatan kualitas suara)
berbasis deep learning untuk audio full-band 48 kHz. Tugas utamanya: **menghilangkan
noise latar** (kipas, AC, keyboard, suara jalanan, gema ruangan) dari rekaman suara
manusia, secara real-time, dengan kompleksitas rendah sehingga bisa jalan di CPU
bahkan perangkat embedded.

Dibuat oleh Rikorose (paper: *DeepFilterNet*, arXiv 2110.05588; *DeepFilterNet2*,
arXiv 2205.05474; *DeepFilterNet3*). Repo ini berisi implementasi Rust (`libDF`),
wrapper Python (`pyDF`), plugin LADSPA untuk PipeWire, dan **model pretrained
DeepFilterNet, DeepFilterNet2, dan DeepFilterNet3** (sudah termasuk di folder
`models/`, jadi tidak perlu unduh model terpisah).

## Kapan dipakai

- Membersihkan audio voice-over / narasi sebelum diedit jadi Reels/TikTok.
- Membersihkan audio VOD/stream yang direkam di ruangan berisik sebelum dipotong
  jadi klip — audio bersih membuat transkripsi (Whisper) dan deteksi reaksi
  (pyannote-audio) jauh lebih akurat.
- Noise suppression real-time untuk mikrofon (plugin LADSPA + PipeWire).
- Tahap pertama pipeline editing otomatis: **VOD → bersihkan audio → transkripsi
  → cari reaksi → potong → punch in → caption**.

## Cara pakai minimal

### Opsi A — binary `deep-filter` (paling mudah, tanpa Python)

Unduh binary dari halaman release GitHub, lalu:

```bash
deep-filter audio-berisik.wav
# hasil: out/audio-berisik.wav (hanya .wav 48 kHz yang didukung)
deep-filter -m models/DeepFilterNet3.zip --pf -o hasil/ rekaman.wav
```

Opsi penting: `-m/--model` (pilih model), `--pf` (aktifkan postfilter),
`-o/--out-dir` (folder output), `-D` (kompensasi delay STFT).

### Opsi B — Python (butuh PyTorch, cocok untuk pipeline otomatis)

```bash
pip install torch torchaudio   # dari pytorch.org, CPU atau CUDA
pip install deepfilternet
deepFilter path/to/noisy_audio.wav --output-dir hasil/
```

```python
from df.enhance import enhance, init_df, load_audio, save_audio

model, df_state, _ = init_df(post_filter=True)
audio, _ = load_audio("rekaman.wav", sr=df_state.sr())
enhanced = enhance(model, df_state, audio)
save_audio("rekaman_bersih.wav", enhanced, sr=df_state.sr())
```

## Catatan buat pengguna

- **Input harus .wav 48 kHz** untuk binary `deep-filter`. Kalau audio dari VOD
  (biasanya 44,1 kHz / AAC), konversi dulu dengan FFmpeg:
  `ffmpeg -i vod.mp4 -ar 48000 rekaman.wav`.
- Model default adalah DeepFilterNet2; DeepFilterNet3 (di folder `models/`)
  kualitasnya lebih bagus — coba itu dulu untuk voice-over.
- Jangan pakai DeepFilterNet untuk musik — ini khusus suara manusia. Untuk
  memisahkan vokal dari musik, pakai **demucs**.
- Berat: folder ini ~104 MB, sebagian besar file model pretrained di `models/`.
- Lisensi: MIT + Apache-2.0. Paper dan demo ada di README.md repo.
- Belum di-install/di-test di VM ini — perintah di atas dari README upstream.

## Sumber

- Repo: https://github.com/Rikorose/DeepFilterNet
- Paper: https://arxiv.org/abs/2305.08227 (DeepFilterNet2 demo paper)
- Demo online: https://huggingface.co/spaces/hshr/DeepFilterNet2

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — deepfilternet 0.5.6 (pip, venv utama). `import df` OK setelah torchaudio diturunkan ke 2.8.0+cpu DAN `pip install soundfile` (tanpa soundfile, CLI gagal "Couldn't find appropriate backend"). CLI `deep-filter-py` OK: model DeepFilterNet3 otomatis terunduh, `test-media/ucapan_DeepFilterNet3.wav` dihasilkan. CATATAN: pip mengeluh deepfilternet mau numpy<2, tapi impor tetap jalan dengan numpy 2.5.5 — abaikan warning pin itu.
