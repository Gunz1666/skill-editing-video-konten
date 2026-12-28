# OpenCV — SKILL

> Pustaka computer vision open-source paling standar di industri. Fondasi hampir semua pipeline video di proyek ini.

- **Sumber:** https://github.com/opencv/opencv
- **Versi di folder ini:** 5.2.0-dev (dari `modules/core/include/opencv2/core/version.hpp`)
- **Lisensi:** Apache-2.0 (`LICENSE`)
- **Bahasa utama:** C++ (dengan binding Python `opencv-python`, Java, JS)
- **Dipakai di postingan:** @e1genqq — "GTA 6 clips studio in 22 repos"

## Apa fungsinya

OpenCV adalah toolkit lengkap untuk membaca, mengolah, dan menganalisis gambar & video:

- **Baca/tulis video & gambar** — `cv2.VideoCapture`, `cv2.VideoWriter`, `cv2.imread/imwrite`; baca frame per frame dari file, kamera, atau stream.
- **Pengolahan gambar** — resize, crop, rotate, flip, blur, threshold, edge detection (Canny), color space (BGR↔RGB/HSV/grayscale).
- **Analisis video** — background subtraction, optical flow, deteksi gerakan, pelacakan objek (tracker bawaan: CSRT, KCF, MOSSE).
- **Deteksi & pengenalan** — face detection (Haar/DNN), ArUco markers, QR/barcode, feature matching (SIFT/ORB), stitching panorama.
- **DNN module** — jalankan model ONNX/TensorFlow/Caffe (mis. YOLO, face detector) langsung tanpa framework berat.
- **Kalibrasi & 3D** — kalibrasi kamera, stereo, estimasi pose.
- **Modul di repo ini:** `core`, `imgproc`, `video`, `videoio`, `dnn`, `objdetect`, `features`, `calib`, `photo`, `stitching`, `ml`, `highgui`, `imgcodecs`, `flann`, `java`, `js`.

Repo ini adalah **source code C++ lengkap** (bukan paket pip). Untuk pemakaian sehari-hari di Python, yang dipakai biasanya paket `opencv-python` dari PyPI — repo ini berguna sebagai referensi, dokumentasi API, dan contoh, atau kalau mau build dari source.

## Kapan dipakai (pipeline pengguna)

Pipeline editing otomatis **VOD → cari reaksi → potong → punch in → caption → kirim**:

| Tahap | Peran OpenCV |
|---|---|
| Baca VOD | `VideoCapture` — ekstrak frame, potong segmen, ambil thumbnail |
| Cari reaksi | Deteksi wajah/gerakan per frame, atau feed frame ke model deteksi via `dnn` |
| Potong | Tulis segmen terpilih dengan `VideoWriter` |
| Punch in | Crop + resize (zoom digital) pada area wajah/aksi |
| Caption | Gambar teks/bounding box di frame (`putText`, `rectangle`) sebelum encode |
| Kirim | Frame hasil olahan diumpankan ke encoder/FFmpeg |

OpenCV adalah **lapisan paling bawah**: hampir semua tool lain di grup ini (supervision, norfair, Real-ESRGAN, RIFE) memakai OpenCV untuk I/O video dan operasi gambar dasar.

## Cara pakai minimal

### 1. Pakai via pip (cara praktis — tanpa build repo ini)

```bash
pip install opencv-python
```

### 2. Baca video, olah frame, tulis hasil

```python
import cv2

cap = cv2.VideoCapture("vod.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter("hasil.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))

while True:
    ok, frame = cap.read()
    if not ok:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)   # contoh olahan
    out.write(cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR))

cap.release()
out.release()
```

### 3. Punch in (crop + zoom) pada area tertentu

```python
import cv2

frame = cv2.imread("frame.jpg")
h, w = frame.shape[:2]
# crop 50% tengah lalu kembalikan ke ukuran penuh = zoom 2x
x, y, cw, ch = w // 4, h // 4, w // 2, h // 2
zoom = cv2.resize(frame[y:y+ch, x:x+cw], (w, h), interpolation=cv2.INTER_LINEAR)
cv2.imwrite("punchin.jpg", zoom)
```

### 4. Deteksi wajah cepat (Haar cascade bawaan)

```python
import cv2

face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
frame = cv2.imread("frame.jpg")
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
for (x, y, w, h) in face.detectMultiScale(gray, 1.1, 4):
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
```

### 5. Build dari source (kalau memang perlu — berat, butuh CMake + compiler)

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j"$(nproc)"
```

## Catatan buat pengguna

- **Jangan build dari source kalau tidak perlu.** Untuk pipeline Python, `pip install opencv-python` sudah cukup; repo ini disimpan sebagai referensi & arsip skill.
- **Repo besar** (~249 MB di folder ini setelah `--depth 1`): modul lengkap + contoh + test. Kalau ruang disk menipis, folder ini kandidat pertama untuk dihapus — paket pip-nya kecil.
- **Warna BGR, bukan RGB!** OpenCV membaca gambar sebagai BGR. Kalau frame diteruskan ke model lain (mis. supervision/PIL), konversi dulu dengan `cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)` — ini sumber bug paling umum.
- **Performa:** operasi per-frame di Python murni lambat untuk VOD panjang; andalkan fungsi OpenCV yang sudah teroptimasi (C++ di baliknya), dan proses tiap N frame saja untuk tahap "cari reaksi" (mis. 1 frame per detik), baru olah penuh pada segmen terpilih.
- **Codec:** `mp4v` gampang tapi kadang tidak diputar di semua player; untuk output akhir Reels/TikTok lebih aman encode via FFmpeg (libx264) setelah OpenCV selesai mengolah frame.
- **Docs resmi:** https://docs.opencv.org/5.x/ — cari nama fungsi di sana kalau contoh di skill ini kurang.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — opencv-python-headless 5.1.0 (pip, venv utama). Baca frame + gambar kotak + convert warna OK. Deteksi wajah: `cv2.FaceDetectorYN` (YuNet, model ONNX 232 KB di test-media/) terverifikasi — 1 wajah di foto orang, skor 0,94. CATATAN: `cv2.CascadeClassifier` (Haar) TIDAK ADA di OpenCV 5.x headless — pakai YuNet sebagai gantinya.
