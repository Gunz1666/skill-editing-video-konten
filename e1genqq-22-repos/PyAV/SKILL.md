# PyAV

## Apa ini

PyAV adalah **binding Python untuk library FFmpeg** (libavformat, libavcodec,
libavfilter, dan kawan-kawan). PyAV memberi akses langsung dan presisi ke
media lewat container, stream, packet, codec, dan frame — plus jembatan ke
NumPy dan Pillow untuk mengolah frame sebagai array/gambar.

Beda dengan memanggil perintah `ffmpeg` lewat shell: PyAV memungkinkan
**membaca dan menulis frame satu per satu di dalam Python**, sehingga logika
pemotongan, filter, dan analisis bisa digabung dalam satu script pipeline
tanpa file perantara.

> Peringatan dari README upstream sendiri: kalau pekerjaanmu bisa selesai
> dengan perintah `ffmpeg` biasa, PyAV justru lebih merepotkan. Pakai PyAV
> hanya kalau butuh kontrol per-frame yang tidak bisa dilakukan `ffmpeg` CLI.

## Kapan dipakai

- Membaca frame video + paket audio secara presisi di dalam pipeline Python
  (misalnya: cari momen reaksi berdasarkan audio, lalu potong tepat di frame
  itu).
- Decode/encode video dengan kontrol penuh: pilih codec, atur bitrate,
  resize/crop frame via NumPy/Pillow sebelum encode ulang.
- Menggabungkan langkah pipeline dalam satu proses Python: baca VOD → analisis
  frame (OpenCV/Supervision) → potong → punch in (crop/zoom) → tulis klip
  baru — tanpa memanggil `ffmpeg` berkali-kali.
- Remuxing / transcoding terprogram (ubah container, ekstrak stream audio
  untuk Whisper/DeepFilterNet).

## Cara pakai minimal

```bash
pip install av   # butuh Python 3.12+, wheel sudah termasuk FFmpeg
```

```python
import av

# --- Baca video, frame demi frame ---
container = av.open("vod.mp4")
for frame in container.decode(video=0):
    img = frame.to_ndarray(format="rgb24")   # NumPy array, siap diolah OpenCV
    # ... deteksi / analisis frame di sini ...
    break

# --- Potong klip (seek + tulis ulang) ---
inp = av.open("vod.mp4")
out = av.open("klip.mp4", mode="w")
in_stream = inp.streams.video[0]
out_stream = out.add_stream("libx264", rate=in_stream.base_rate)
out_stream.width, out_stream.height = in_stream.width, in_stream.height

inp.seek(int(10 * av.time_base))   # lompat ke detik ke-10
for packet in inp.demux(in_stream):
    for frame in packet.decode():
        out.mux(out_stream.encode(frame))
out.close()

# --- Ekstrak audio untuk Whisper / DeepFilterNet ---
inp = av.open("vod.mp4")
out = av.open("audio.wav", mode="w")
out_stream = out.add_stream("pcm_s16le", rate=48000)
for frame in inp.decode(audio=0):
    out.mux(out_stream.encode(frame.resample(48000)))
out.close()
```

## Catatan buat pengguna

- **Peran di pipeline:** PyAV adalah "lem" Python antara FFmpeg dan
  library analisis (OpenCV, Supervision, Norfair, Whisper). Kalau hanya
  butuh potong video sederhana, perintah `ffmpeg -ss ... -t ...` jauh lebih
  cepat ditulis — pakai PyAV saat logikanya butuh Python (mis. potong
  berdasarkan hasil deteksi, bukan timestamp tetap).
- Butuh **Python 3.12+**; wheel PyPI sudah membundel FFmpeg 9.x, jadi tidak
  perlu install FFmpeg sistem untuk pemakaian dasar.
- Frame bisa diubah ke NumPy (`to_ndarray`) atau Pillow (`to_image`) —
  cocok untuk digabung dengan OpenCV/Supervision di tahap "cari reaksi".
- Catatan dari `AGENTS.md` repo ini (aturan dev upstream): build dari source
  memakai `make`, test `make test`, lint `make lint`, dan kode memakai
  Cython — tapi **tidak perlu di-build dari source** untuk pemakaian biasa;
  cukup `pip install av`. Sesuai tugas, repo ini TIDAK di-install/di-build/
  di-test di VM ini.
- Dokumentasi: https://pyav.basswood.io

## Sumber

- Repo: https://github.com/PyAV-Org/PyAV
- Dokumentasi: https://pyav.basswood.io
- PyPI: https://pypi.org/project/av

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — av (PyAV) 19.0.2 (pip, venv utama). Buka `sumber.mp4`, decode 240 frame (1280×720) OK, frame bisa diubah ke numpy array untuk OpenCV. Dipakai pipeline untuk inspeksi video dari Python.
