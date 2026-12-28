# librosa — Skill

> Sumber: https://github.com/librosa/librosa
> Lisensi: **ISC** (lisensi permisif, mirip MIT/BSD)
> Status: **TERINSTAL & TERVERIFIKASI** — 2026-11-23, di venv folder ini.

## Apa fungsinya

librosa adalah pustaka Python untuk analisis audio/musik: deteksi **tempo & beat** (sinkron animasi dengan musik), deteksi onset, chroma, MFCC, pitch, dan pemisah vokal/instrumen (dasar). Dipakai untuk sinkronisasi animasi/motion dengan beat lagu di video Mra News / TikTok.

## Instalasi (sudah dilakukan di VM ini)

```bash
export TMPDIR=~/tmp   # /tmp VM hanya 512 MB
python3 -m venv 18-librosa/venv
18-librosa/venv/bin/pip install librosa
# -> librosa 1.0.1, numpy 2.5.5, scipy 1.18.1, numba 0.68.1, soundfile 0.14.0
```

Catatan: Python sistem VM punya numpy **1.26.4** (lama) — librosa butuh numpy 2.x, jadi wajib venv sendiri. Jangan instal ke Python sistem.

## Cara pakai

```bash
source 18-librosa/venv/bin/activate
python -c "import librosa; print(librosa.__version__)"
```

```python
import librosa

y, sr = librosa.load("lagu.mp3", sr=22050)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
beat_times = librosa.frames_to_time(beats, sr=sr)  # detik tiap ketukan
print("Tempo:", float(tempo), "BPM")

onsets = librosa.onset.onset_detect(y=y, sr=sr)    # awal tiap bunyi
chroma = librosa.feature.chroma_cqt(y=y, sr=sr)    # nada/akord
```

## Verifikasi nyata (2026-11-23)

File uji `test-beat-120bpm.wav` (dibuat di folder ini): ketukan 440 Hz tiap 0,5 detik selama 4 detik = **120 BPM** asli.

```
$ venv/bin/python -c "... beat_track ..."
tempo: 117.45 BPM        (mendekati 120 BPM asli — toleransi deteksi)
jumlah beat: 7
waktu beat (detik): [0.53 1.02 1.53 2.02 2.53 3.02 3.53]
durasi: 4.0 detik | onset terdeteksi: 15
```

## Masih butuh

- Tidak ada untuk pemakaian dasar. Venv sudah berisi semua dependensi; aktifkan dengan `source venv/bin/activate`.
