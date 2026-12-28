# stable-ts — Skill

> Sumber: https://github.com/jianfch/stable-ts
> Versi di folder ini: 2.19.1 (file `stable_whisper/_version.py`)
> Lisensi: MIT
> ⚠️ **Penting: pengembangan repo ini dihentikan tanpa batas waktu**
> (catatan di atas README). Masih bisa dipakai, tapi jangan berharap update
> atau perbaikan bug baru — pertimbangkan alternatif kalau ada yang rusak.

## Apa fungsinya

stable-ts adalah modifikasi Whisper (OpenAI) yang menghasilkan timestamp
jauh lebih stabil dan akurat — sampai level **per kata** (word-level
timestamps) — plus fitur tambahan: VAD (voice activity detection) untuk
memotong jeda diam, dan regrouping kata menjadi segmen berdasarkan tanda
baca dan jeda bicara. Singkatnya: Whisper biasa memberi tahu *kapan*
sebuah kalimat diucapkan; stable-ts memberi tahu *kapan tiap kata*
diucapkan, dengan waktu yang tidak loncat-loncat.

## Kapan dipakai

- **Langkah caption pipeline pengguna:** membuat subtitle/caption yang
  nempel persis di tiap kata (gaya karaoke / kata-per-kata yang muncul
  mengikuti ucapan) untuk Reels/TikTok/Shorts.
- Memotong klip presisi: tahu persis detik mulai–selesai sebuah kalimat
  atau kata, jadi potongan tidak kepotong ujungnya.
- Membersihkan jeda diam dari rekaman dengan VAD sebelum dipotong.
- Mengelompokkan kata menjadi kalimat/segmen yang rapi untuk subtitle.

## Cara pakai minimal

Instal (butuh Python + Whisper terinstal):

```bash
pip install -U stable-ts
```

Contoh pakai dari Python:

```python
import stable_whisper

# Transkrip + timestamp per kata (model base, Bahasa Indonesia)
model = stable_whisper.load_model("base")
result = model.transcribe("audio.mp3", language="id")

# Simpan subtitle SRT/VTT/JSON
result.to_srt_vtt("output.srt", word_level=True)
result.to_json("output.json")

# Lihat timestamp per kata
for seg in result:
    for word in seg.words:
        print(f"{word.start:.2f}s - {word.end:.2f}s: {word.word}")

# Aktifkan VAD supaya jeda diam tidak masuk transkrip
result = model.transcribe("audio.mp3", language="id", vad=True)
```

## Catatan buat pengguna

- **Repo ini sudah tidak dikembangkan lagi** — kalau nanti ada masalah
  (mis. tidak cocok dengan versi Whisper terbaru), solusinya: pin versi
  Whisper yang dikenal cocok, atau pindah ke tool word-timestamp lain
  (mis. `whisper-timestamped` atau fitur word timestamp di WhisperX).
- Ini membungkus Whisper Python, jadi tetap butuh PyTorch + model Whisper —
  beratnya sama seperti Whisper biasa. Untuk mesin tanpa GPU, transkripsi
  dulu dengan `whisper.cpp`, lalu cari cara lain untuk word-timestamp.
- Output JSON-nya enak diparse script: dari situ script bisa memilih
  kata/kalimat pemicu ("waw", "gila", nama momen) lalu memotong video di
  timestamp itu.
- Folder ini hanya salinan kode sumber (clone `--depth 1`, `.git` dihapus).
  Belum diinstal — instal dengan `pip` saat mau dipakai.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — stable-ts 2.19.1 (impor `stable_whisper`, pip, venv utama). Transkripsi + timestamp per kata OK: 8–9 kata terdeteksi dari ucapan.wav, SRT word-level tersimpan (`test-media/ucapan-stable.srt`, kata aktif berformat warna). Dipakai pipeline untuk caption karaoke.
