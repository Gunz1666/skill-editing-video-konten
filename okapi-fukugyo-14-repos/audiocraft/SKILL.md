# MusicGen / AudioCraft — Skill

> Tulis suasana dengan kata-kata, BGM jadi. Framework generatif audio Meta:
> MusicGen (teks → musik), AudioGen (teks → suara umum), EnCodec (codec
> audio neural), JASCO, MAGNeT.
> Repo: https://github.com/facebookresearch/audiocraft

## Fakta

- **Versi terinstal:** audiocraft **1.4.0a2** (clone `--depth 1`, 24 Nov 2026)
- **Lisensi kode:** MIT — **tetapi bobot model MusicGen: CC-BY-NC 4.0
  (NON-KOMERSIAL saja!)**. Tertulis di `model_cards/MUSICGEN_MODEL_CARD.md`:
  *"Code is released under MIT, model weights are released under CC-BY-NC 4.0."*
  Jangan pakai hasil MusicGen untuk konten komersial tanpa memeriksa
  lisensi ini.
- **Lokasi di VM:** `~/workspace/custom-skills/okapi-fukugyo-14-repos/audiocraft/`
- **Venv sendiri:** `audiocraft/.venv/` (Python 3.12, torch CPU)
- **Status:** ✅ TERVERIFIKASI — generate 2 detik dengan `musicgen-small`
  di CPU berhasil (lihat `contoh-musicgen-small.wav`)

## Cara instal (sudah dilakukan di VM ini)

```bash
cd ~/workspace/custom-skills/okapi-fukugyo-14-repos
git clone --depth 1 https://github.com/facebookresearch/audiocraft.git audiocraft
cd audiocraft
python3 -m venv .venv
.venv/bin/pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install numpy einops hydra-core hydra_colorlog julius num2words \
    sentencepiece huggingface_hub tqdm transformers librosa soundfile \
    encodec av flashy spacy torchmetrics torchdiffeq xformers
.venv/bin/pip install -e . --no-deps
```

Versi yang terpasang (24 Nov 2026): torch **2.15.0+cpu**, torchaudio
2.11.1+cpu, transformers 5.24.0, numpy 2.5.5, spacy 3.8.18, xformers
0.0.36, av 19.0.2, encodec 0.1.1, librosa 1.0.1.

Folder `.git` sudah dihapus. Total folder ±2,0 GB (mayoritas `.venv/`).

### Kenapa TIDAK pakai requirements.txt apa adanya

`requirements.txt` bawaan mematok versi lama yang **tidak bisa diinstal di
Python 3.12 VM ini**: `torch==2.1.0` (tidak ada wheel cp312),
`numpy<2.0.0`, `spacy==3.7.6`, `torchvision==0.16.0`, `torchtext==0.16.0`,
`xformers<0.0.23`. Karena itu dependensi diinstal manual dengan versi
modern yang kompatibel, lalu audiocraft diinstal `--no-deps`. Peringatan
pip *"audiocraft requires torchaudio<2.1.2 / xformers<0.0.23"* adalah
konsekuensi yang disengaja dan tidak mengganggu impor/generate.

### Dependensi yang sempat hilang (ditambahkan manual)

- `xformers` — impor keras di `audiocraft/modules/transformer.py`
  (`from xformers import ops`), tanpa fallback. Wajib ada walau backend
  yang dipakai akhirnya `torch`.
- `torchdiffeq` — impor keras di `audiocraft/models/flow_matching.py`.

## Pemakaian — model kecil di CPU (TERVERIFIKASI)

Contoh lengkap: `test_musicgen.py` (jalankan `.venv/bin/python
test_musicgen.py` dari folder repo). Intinya:

```python
from omegaconf import OmegaConf
from audiocraft.data.audio import audio_write
from audiocraft.models import builders
from audiocraft.models.loaders import (
    _delete_param, load_compression_model, load_lm_model_ckpt)
from audiocraft.models.musicgen import MusicGen

pkg = load_lm_model_ckpt("facebook/musicgen-small")
cfg = OmegaConf.create(pkg["xp.cfg"])
cfg.device = "cpu"
cfg.dtype = "float32"
_delete_param(cfg, "conditioners.self_wav.chroma_stem.cache_path")
_delete_param(cfg, "conditioners.args.merge_text_conditions_p")
_delete_param(cfg, "conditioners.args.drop_desc_p")
cfg.transformer_lm.memory_efficient = False  # WAJIB di CPU (lihat bawah)
lm = builders.get_lm_model(cfg)
lm.load_state_dict(pkg["best_state"])
lm.eval(); lm.cfg = cfg
compression_model = load_compression_model("facebook/musicgen-small", device="cpu")
model = MusicGen("facebook/musicgen-small", compression_model, lm)

model.set_generation_params(duration=2, use_sampling=True, top_k=250, temperature=1.0)
wav = model.generate(["a cheerful funky bassline, upbeat"], progress=True)
audio_write("contoh-musicgen-small", wav[0].cpu(), model.sample_rate,
            strategy="loudness", loudness_compressor=True)
```

Hasil verifikasi (24 Nov 2026, VM 4 CPU / RAM 7 GB, tanpa GPU):

| Tahap | Hasil |
|---|---|
| `MODEL LOADED` | 87,0 detik (unduh musicgen-small ±320 MB + T5-base ±850 MB, sekali saja; cache di `~/.cache/huggingface/`) |
| `GENERATED` 2 detik | **87,6 detik**, shape `(1, 1, 64000)` |
| File | `contoh-musicgen-small.wav` — pcm_s16le, 32 kHz, mono, 2,000 dtk, 128.078 B; peak 0,79, RMS 0,19 (tidak sunyi) |
| RAM puncak proses | ±3,1 GB |

## Jebakan CPU (wajib dibaca sebelum generate)

1. **`MusicGen.get_pretrained()` GAGAL di CPU.** Checkpoint meminta
   `transformer_lm.memory_efficient=True`, yang memanggil
   `xformers.ops.memory_efficient_attention` — kernel CUDA (mslk) yang
   tidak tersedia di torch CPU. Errornya:
   `ImportError: xformers is not installed` dari
   `_verify_xformers_memory_efficient_compat()` (pesan menyesatkan —
   xformers sudah terinstal, yang hilang adalah kernel CUDA-nya).
   Perbaikan: muat model manual seperti contoh di atas dengan
   `cfg.transformer_lm.memory_efficient = False` — attention beralih ke
   backend PyTorch biasa. **Tidak ada kode upstream yang diubah.**
2. **`mslk` tidak menolong.** Paket `mslk` dari PyPI hanya stub 0.0.0;
   `pip install mslk --index-url https://download.pytorch.org/whl/cpu`
   tidak menyediakan `memory_efficient_attention` di CPU.
3. **SANGAT lambat di CPU.** 2 detik audio ≈ 88 detik generate
   (±44× real-time). Estimasi kasar: 30 detik ≈ 22 menit, 60 detik ≈
   45 menit. Untuk BGM panjang, render di GPU (Colab/Kaggle/RunPod)
   atau potong jadi klip-klip pendek.
4. **RAM.** `musicgen-small` saja memuncak ±3,1 GB. Model `medium`
   (1,5B) dan `large` (3,3B) **belum dicoba dan hampir pasti tidak muat /
   jauh lebih lambat** di RAM 7 GB — jangan coba tanpa GPU.
5. Unduhan pertama butuh internet ke Hugging Face (±1,2 GB total untuk
   `musicgen-small` + text encoder T5-base + EnCodec). Tanpa token HF
   tetap bisa (unauthenticated, limit rate lebih rendah).

## Batasan

- **Lisensi model CC-BY-NC 4.0 — NON-KOMERSIAL.** BGM hasil MusicGen
  tidak boleh dipakai untuk konten komersial (termasuk video Mra News
  yang dimonetisasi) tanpa izin/pengecualian. Untuk BGM komersial, pakai
  Tone.js (MIT, folder `tonejs/`) atau musik royalty-free.
- Hanya `musicgen-small` (300M) yang terverifikasi di VM ini.
- Kualitas `small` di bawah `medium`/`large` (sesuai catatan demo resmi).
- AudioGen, JASCO, MAGNeT, MultiBandDiffusion ikut terinstal (satu
  framework) tetapi **belum diuji** — uji terpisah sebelum dipakai.

## Kapan dipakai

- BGM pendek (bumper/intro 2–10 detik) untuk video, saat GPU tidak ada
  dan waktu render bukan masalah.
- Eksperimen prompt musik ("funky bassline", "lo-fi piano", dll.).
- Pasangan Tone.js: MusicGen untuk melodi/BGM, Tone.js untuk jingle
  synth/efek dan mixing offline.

## File penting

- `test_musicgen.py` — contoh generate 2 detik (CPU-safe)
- `test_musicgen.log` — log lengkap run yang berhasil
- `contoh-musicgen-small.wav` — hasil generate contoh (2 detik)
- `model_cards/MUSICGEN_MODEL_CARD.md` — kartu model + lisensi CC-BY-NC 4.0
- `demos/musicgen_demo.ipynb` — demo resmi (butuh GPU untuk nyaman)
