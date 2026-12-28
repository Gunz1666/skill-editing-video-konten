# pyannote-audio — Skill

> Sumber: https://github.com/pyannote/pyannote-audio
> Versi di folder ini: tidak ada nomor versi statis di file (versi diambil
> dari git/VCS via `hatch-vcs` di `pyproject.toml`)
> Lisensi: MIT (kode); model pretrained punya lisensi/ketentuan sendiri

## Apa fungsinya

pyannote.audio adalah toolkit Python (PyTorch) untuk **speaker
diarization** — menjawab "siapa bicara, kapan?" dalam sebuah rekaman.
Diberi file audio, ia membagi rekaman menjadi segmen per pembicara
(SPEAKER_00, SPEAKER_01, dst.) lengkap dengan timestamp mulai–selesai
tiap giliran bicara. Pipeline siap pakai (`speaker-diarization-community-1`)
sudah dilatih dan tinggal dipakai.

## Kapan dipakai

- **Langkah "siapa yang bicara" di pipeline pengguna:** di VOD/klip yang
  ada lebih dari satu orang (collab, reaksi bareng, Discord call), pisahkan
  giliran bicara tiap orang sebelum memilih momen.
- Fokus ke pembicara tertentu: mis. hanya potong bagian saat pengguna
  bereaksi, bukan saat teman satu call yang bicara.
- Membersihkan/menandai segmen tumpang tindih (dua orang bicara bersamaan)
  sebelum caption dipasang.
- Dikombinasikan dengan Whisper: diarization memberi tahu *siapa*,
  Whisper memberi tahu *apa yang diucapkan* — digabung jadi transkrip
  berlabel pembicara.

## Cara pakai minimal

Instal (butuh Python 3.9+, PyTorch):

```bash
pip install pyannote.audio
# atau dengan uv (disarankan README): uv add pyannote.audio
```

Contoh pakai dari Python:

```python
from pyannote.audio import Pipeline

# Pipeline diarization open-source (community-1).
# BUTUH token Hugging Face (akun sendiri) untuk mengunduh modelnya.
pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-community-1",
    token="TOKEN_HF_ANDA",
)

diarization = pipeline("audio.wav")
for turn, _, speaker in diarization.itertracks(yield_label=True):
    print(f"{turn.start:.1f}s - {turn.end:.1f}s: {speaker}")
```

## Catatan buat pengguna

- **Butuh token Hugging Face untuk mengunduh model pretrained** (akun
  sendiri, gratis; model `pyannote/speaker-diarization-community-1`).
  Token itu urusan nanti saat instalasi — tidak diminta/dikumpulkan di sini.
- Ada juga layanan premium `pyannoteAI` (berbayar) dengan pipeline
  `precision-2` — untuk kebutuhan biasa, pipeline community-1 sudah cukup.
- Diarization paling akurat kalau audio jernih dan pembicara tidak terlalu
  sering tumpang tindih. Untuk klip game dengan musik keras di latar,
  hasilnya bisa kurang rapi — coba dulu di sampel pendek.
- Butuh PyTorch + (idealnya) GPU untuk file panjang; di CPU tetap jalan
  tapi lambat.
- Folder ini hanya salinan kode sumber (clone `--depth 1`, `.git` dihapus).
  Belum diinstal — instal dengan `pip` saat mau dipakai.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL (impor OK) — pyannote-audio 4.1.1 (pip, venv utama). BLOKIR untuk pemakaian nyata: model diarization ("siapa bicara kapan") butuh token Hugging Face — hanya pengguna yang bisa membuatnya, jangan coba login. CATATAN: torchcodec tidak terinstal benar (libnvrtc.so.13 hilang, efek samping torch CPU) — decode audio built-in pyannote gagal; solusinya preload audio sebagai tensor in-memory.
