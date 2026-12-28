# voicebox-clone-suara

- **Nama:** voicebox-clone-suara
- **Isi:** Voicebox, studio suara AI open-source local-first (alternatif lokal ElevenLabs): clone suara, generate speech, dictation, API REST + MCP.
- **Sumber resmi:** https://github.com/jamiepine/voicebox
- **Versi:** 0.7.1
- **Commit sumber:** 3448b18eb769349bf64a1e54737aa368a1446678 (16 Dec 2026)
- **Tanggal diinstall:** 23 Dec 2026
- **Lisensi:** MIT (file `source/LICENSE`). Lisensi model per engine berbeda-beda, cek sebelum pemakaian komersial. OmniVoice weights CC-BY-NC (non-komersial).

## Catatan izin dan keamanan

Clone repo ini sebelumnya gagal execution-risk check sistem pada 23 Dec 2026 dan dihentikan. Pemilik memberi izin eksplisit pada 23 Dec 2026 untuk lanjut install secara terpisah dengan nama voicebox-clone-suara.

Security check sebelum install (23 Dec 2026):
- Isi dibaca dulu (README, LICENSE, backend, requirements), tidak ada `curl | bash`, tidak ada script maintainer yang dijalankan.
- Scan pola berbahaya: tidak ditemukan `curl|bash`/`wget|bash`/`os.system`/`shell=True`/`pickle.load` di kode backend; `subprocess` hanya untuk ffmpeg dan GPU guard dengan argumen list.
- Yang diinstall hanya source resmi (tanpa `.git`) di `source/` plus venv Python minimal untuk engine ringan Kokoro. Aplikasi desktop Tauri tidak dibuild, script di `source/scripts/` tidak dijalankan.
- Jangan jalankan script apa pun dari folder ini tanpa persetujuan pemilik. Jangan clone suara orang lain tanpa izin orangnya.

## Yang terinstall di VM (tanpa GPU)

- `source/` — source Voicebox 0.7.1 utuh (44 MB), termasuk backend FastAPI dan 9 engine TTS.
- `venv/` — Python 3.12, torch 2.10.0+cpu, kokoro 0.9.4, misaki[en] 0.9.4, transformers 4.57.6, librosa, soundfile, fastapi, pydantic, en_core_web_sm. Total venv sekitar 1,8 GB.
- Model Kokoro-82M (`hexgrad/Kokoro-82M`, sekitar 350 MB, Apache-2.0) terdownload di cache HuggingFace saat uji pertama.
- Dependensi backend penuh (semua engine: qwen-tts, Zipvoice/LuxTTS dari git, chatterbox, tada, pedalboard, fastmcp, dll) SENGAJA tidak diinstall: berat, sebagian dari git, dan engine cloning besar tidak realistis di CPU VM ini. Server Voicebox penuh (`python -m backend.main`) karena itu belum dijalankan; yang terverifikasi adalah jalur engine Kokoro lewat backend resmi Voicebox.

Catatan versi: torch harus 2.10.0+cpu di sini. Torch 2.16 menghilangkan `torch.jit.script` dan mematahkan spacy-curated-transformers yang dipakai misaki. Transformers dipin `<=4.57.6` sesuai requirements Voicebox.

Catatan download model: set `HF_HUB_DISABLE_XET=1` sebelum generate pertama. Tanpa itu download model dari HuggingFace macet di 0 byte di VM ini.

## Engine dan bahasa

| Engine | Bahasa | Catatan |
|---|---|---|
| Kokoro 82M | en, es, fr, hi, it, pt, ja, zh | Paling ringan, CPU realtime, 54 suara preset. BUKAN clone dari audio bebas. Terinstall dan terverifikasi. |
| LuxTTS | en | Ringan, cloning, belum terinstall dependensinya. |
| Chatterbox Multilingual | 23 bahasa termasuk ms (Melayu) | Cloning, model sekitar 3,2 GB, belum terinstall. |
| Chatterbox Turbo | en | Tag emosi `[laugh]` dll, belum terinstall. |
| Qwen3-TTS / CustomVoice / VoiceDesign | 10 bahasa | Cloning/preset/desain suara, model 1,2-3,5 GB, belum terinstall. |
| TADA 1B/3B | en / 10 bahasa | Model 4-8 GB, belum terinstall. |
| OmniVoice | 24 bahasa termasuk ms | Weights non-komersial, belum terinstall. |

**Bahasa Indonesia: tidak ada engine Voicebox yang resmi mendukung bahasa Indonesia.** Yang paling dekat adalah Melayu (`ms`) di Chatterbox Multilingual dan OmniVoice, yang belum terinstall dan modelnya besar untuk CPU. Kokoro tidak punya bahasa Indonesia sama sekali; teks Indonesia yang dipaksa lewat pipeline Inggris akan dibaca dengan pelafalan Inggris. Untuk voiceover Indonesia yang natural, Voicebox di VM ini belum jadi jawaban; pakai untuk suara Inggris/preset dulu.

## Cara pakai (jalur terverifikasi)

```bash
cd ~/workspace/custom-skills/voicebox-clone-suara
HF_HUB_DISABLE_XET=1 venv/bin/python -u uji_kokoro.py
```

Script `uji_kokoro.py` memanggil `KokoroTTSBackend` resmi dari `source/backend/backends/kokoro_backend.py` dengan suara preset `af_heart`. Untuk teks sendiri, ubah daftar `cases` di script itu, atau import backend yang sama dari script baru:

```python
import os, sys, asyncio
os.environ["VOICEBOX_FORCE_CPU"] = "1"
sys.path.insert(0, "source")
from backend.backends.kokoro_backend import KokoroTTSBackend
backend = KokoroTTSBackend()
audio, sr = asyncio.run(backend.generate("Hello world", {"preset_voice_id": "af_heart"}, language="en"))
```

Suara preset Kokoro lain: `af_bella`, `am_michael`, `bf_emma`, `bm_george`, dan seterusnya (daftar lengkap di `source/backend/backends/kokoro_backend.py`).

## Status verifikasi

**TERVERIFIKASI GENERATE NYATA (23 Dec 2026)** — lewat backend Kokoro resmi Voicebox di CPU VM:

- `uji-voicebox-kokoro-en.wav` — teks Inggris, suara `af_heart`, 24 kHz, durasi 4,66 detik, RMS 0,0502, peak 0,352, 223.724 byte. Proses pertama 29,5 detik termasuk load model.
- `uji-voicebox-kokoro-id.wav` — teks Indonesia dipaksa lewat pipeline Inggris, durasi 3,58 detik, RMS 0,0478, peak 0,302. Audio keluar tetapi pelafalannya Inggris, bukan Indonesia natural. Ini bukti keterbatasannya, bukan fitur bahasa Indonesia.
- Generate berikutnya sekitar 3,3 detik untuk kalimat pendek setelah model termuat.
