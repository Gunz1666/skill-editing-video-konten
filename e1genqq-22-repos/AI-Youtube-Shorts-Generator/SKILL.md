# AI-Youtube-Shorts-Generator — AI Shorts Generator

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini. Dokumen ini ditulis dari README resmi repo (diambil sebagai teks biasa, 21 Nov 2026).

- **Repo:** https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Find highlights and crop vertical clips"
- **Lisensi:** MIT
- **Peran di pipeline:** **otak highlight** — video panjang masuk, Shorts vertikal 9:16 berperingkat viral keluar.

## Apa itu

Alternatif open source gratis untuk Opus Clip / Vidyo.ai / Klap / SubMagic. Diberi URL YouTube (atau file lokal), ia mengunduh video, mentranskripsi dengan Whisper, meminta LLM memilih momen paling viral (hook, emotional peak, opinion bomb, revelation, konflik, kutipan), lalu me-render klip vertikal dengan skor + alasan tiap klip. Tanpa langganan $20–300/bulan, tanpa watermark, tanpa batas menit.

## Kapan dipakai

- Punya VOD/stream panjang dan mau diubah jadi 3–5 Shorts/Reels/TikTok tanpa menonton ulang semuanya.
- Mau alur "VOD → highlight → potong → caption → kirim" yang hampir penuh otomatis.
- Mau kontrol penuh atas algoritma highlight (framework virality-nya bisa diedit di `shorts_generator/highlights.py`).

## Dua mode

| Mode | Cara kerja | Butuh kunci |
|---|---|---|
| `api` (default) | Semua langkah via MuAPI (download, transkrip, ranking, crop) | `MUAPI_API_KEY` |
| `local` | Jalan di mesin sendiri: yt-dlp + faster-whisper + ffmpeg/OpenCV face tracking; hanya langkah LLM yang remote | `OPENAI_API_KEY` atau `GEMINI_API_KEY` |

Mode `local` paling cocok untuk VM ini: semua tool-nya (yt-dlp, Whisper, ffmpeg, OpenCV) sudah terinstal di sini, kecuali kunci LLM-nya.

## Cara pakai minimal

```bash
git clone https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator.git
cd AI-Youtube-Shorts-Generator
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-local.txt   # hanya untuk --mode local

# Mode API (butuh MUAPI_API_KEY di .env)
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Mode lokal (butuh OPENAI_API_KEY atau GEMINI_API_KEY di .env)
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --mode local

# File lokal langsung (tanpa YouTube)
python main.py "/path/ke/video.mp4" --mode local

# Opsi berguna
python main.py "URL" --mode local --num-clips 5 --aspect-ratio 9:16 --output-json result.json
```

Hasil mode lokal: `./output/short_01.mp4`, `short_02.mp4`, … + cache transkrip `.srt`.

Sebagai library Python:

```python
from shorts_generator import generate_shorts
result = generate_shorts("/path/ke/video.mp4", num_clips=5, aspect_ratio="9:16", mode="local")
for short in result["shorts"]:
    print(short["score"], short["title"], short["clip_url"])
```

## Catatan buat pengguna

- **Ini repo yang paling dekat dengan "editing otomatis" yang kamu minta** — satu perintah mengubah VOD jadi Shorts. Prioritas untuk dicoba setelah repo-nya berhasil di-clone.
- Mode lokal butuh kunci OpenAI atau Gemini **hanya untuk memilih highlight**; transkripsi + crop jalan lokal. Alternatif tanpa kunci LLM sama sekali: ganti langkah ranking dengan skrip sendiri berbasis transkrip Whisper (lihat `CONTOH-PIPELINE.md` di folder kerja ini).
- Catatan YouTube di VM ini: yt-dlp dari IP VM ini kena bot check YouTube ("Sign in to confirm you're not a bot") — unduh video YouTube langsung dari VM butuh cookies browser; file lokal tidak kena masalah ini.
- Video >30 menit otomatis di-chunk 20 menit dengan overlap 60 detik; highlight yang tumpang tindih digabung berdasarkan skor.
- Lisensi MIT — boleh dipakai untuk konten komersial.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (repo TIDAK ter-clone — terblokir pemeriksaan risiko eksekusi). Dua mode: `api` (butuh kunci MuAPI) dan `local` (yt-dlp + faster-whisper + ffmpeg/OpenCV; butuh OPENAI_API_KEY atau GEMINI_API_KEY HANYA untuk ranking highlight). Semua building block mode lokal sudah terverifikasi jalan di VM ini (lihat yt-dlp, whisper, opencv, ffmpeg). CLI: `python main.py URL --mode local --num-clips 5 --aspect-ratio 9:16 --output-json result.json`.
