# Norfair — SKILL

> Pustaka tracking multi-objek Python yang ringan dan bisa dikustom: tempelkan tracking real-time di atas detector apa pun.

- **Sumber:** https://github.com/tryolabs/norfair
- **Versi di folder ini:** tidak terbaca — clone tertunda (lihat status di bawah)
- **Lisensi:** BSD-3-Clause
- **Bahasa:** Python (mendukung Python 3.8+; versi 2.2.0 adalah yang terakhir dites untuk Python 3.7)
- **Dipakai di postingan:** @e1genqq — "GTA 6 clips studio in 22 repos"

## ⚠️ Status clone

**Repo belum ter-clone ke folder ini.** Clone sempat berjalan (mencapai ~88 MB) lalu dihentikan karena sistem memunculkan execution-risk check saat proses clone masih berjalan; git menghapus folder parsialnya sendiri saat dibatalkan. Folder ini untuk sementara hanya berisi `SKILL.md` dan `skill.yaml` (dokumentasi dari README GitHub).

Untuk melengkapi nanti (setelah ada persetujuan lanjut): hapus dulu folder stub ini, lalu jalankan `git clone --depth 1 https://github.com/tryolabs/norfair norfair` dan hapus `.git` di dalamnya.

## Apa fungsinya

Norfair menambahkan pelacakan objek ke detector apa pun hanya dengan beberapa baris kode:

- **Tracking berbasis titik** — detector apa pun yang mengeluarkan koordinat `(x, y)` bisa dipakai: centroid bounding box, keypoint pose (OpenPose/AlphaPose), sampai titik 3D.
- **Kalman filter + distance function** — Norfair memprediksi posisi objek dari posisi sebelumnya, lalu mencocokkannya dengan deteksi baru. Distance function bawaan tersedia (mis. `euclidean`) dan bisa dibuat sendiri, jadi strategi tracking bisa dikustom penuh.
- **Mendukung kamera bergerak** — estimasi gerak kamera (pan, tilt, rotasi, zoom) supaya tracking tetap akurat.
- **Re-identification (ReID)** — kenali lagi objek yang sempat tertutup/oklusi lewat appearance embedding.
- **N-dimensional tracking** — lacak titik 2D, 3D, atau lebih; juga tracking objek kecil (via SAHI) dan multi-class (box + keypoint sekaligus).
- **Utilitas video** — class `Video` dan `draw_tracked_objects` untuk loop inference video berbasis frame OpenCV.
- **Benchmark** — skor MOT17/MOT20 tersedia (MOTA ~88% di MOT17 train, ~94% di MOT20 train dengan deteksi YOLOX ByteTrack).

Cara kerjanya: generalisasi SORT ke deteksi dengan jumlah titik yang berubah-ubah, dengan distance minimizer sendiri (bukan Hungarian standar) plus filtering saat matching.

## Kapan dipakai (pipeline pengguna)

Pipeline editing otomatis **VOD → cari reaksi → potong → punch in → caption → kirim**:

| Tahap | Peran norfair |
|---|---|
| Cari reaksi | Lacak orang/wajah antar frame; perubahan posisi/kecepatan track = sinyal gerakan/reaksi |
| Potong | Track yang stabil menandai segmen berisi orang yang sama; track yang hilang = kandidat batas potongan |
| Punch in | Posisi track (centroid/box) per frame → koordinat crop yang **halus dan stabil**, tidak lompat-lompat |
| Caption/visual | ID track stabil untuk memberi label konsisten ("orang 1", "orang 2") di preview |

Norfair adalah **alternatif tracking** yang lebih fleksibel dibanding `sv.ByteTrack` bawaan supervision: kalau butuh distance function sendiri, tracking keypoint pose, atau kamera bergerak, pakai norfair. Kalau kebutuhan standar (box orang + ID stabil), ByteTrack di supervision sudah cukup.

## Cara pakai minimal

### 1. Instal

```bash
pip install norfair
# dengan helper video (OpenCV) dan/atau metrik evaluasi:
pip install norfair[video]
pip install norfair[metrics,video]
```

### 2. Tracking di atas detector (contoh README: Detectron2)

```python
import cv2
from norfair import Detection, Tracker, Video, draw_tracked_objects

video = Video(input_path="video.mp4")
tracker = Tracker(distance_function="euclidean", distance_threshold=20)

for frame in video:
    detections = detector(frame)  # detector apa pun
    detections = [Detection(p) for p in centroids]  # list titik (x, y)
    tracked_objects = tracker.update(detections=detections)
    draw_tracked_objects(frame, tracked_objects)
    video.write(frame)
```

### 3. Tracking centroid bounding box dari YOLO (pola umum)

```python
from norfair import Detection, Tracker
import numpy as np

tracker = Tracker(distance_function="euclidean", distance_threshold=30)

# tiap frame: boxes = hasil YOLO, format (x1, y1, x2, y2)
detections = []
for (x1, y1, x2, y2) in boxes:
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    detections.append(Detection(points=np.array([cx, cy])))

tracked = tracker.update(detections=detections)
for obj in tracked:
    print(obj.id, obj.estimate)  # id stabil + posisi terestimasi
```

### 4. Estimasi gerak kamera (kamera bergerak)

```python
from norfair import Tracker
from norfair.camera_motion import CameraMotionEstimator  # lihat docs untuk API persisnya

tracker = Tracker(
    distance_function="euclidean",
    distance_threshold=20,
    # + pasang estimator gerak kamera sesuai dokumentasi
)
```

## Catatan buat pengguna

- **Bukan detector.** Norfair hanya melacak; detector (YOLO/Detectron2/dll.) tetap dibutuhkan sebagai sumber deteksi.
- **`distance_threshold` adalah parameter kunci** — terlalu kecil: track gampang putus; terlalu besar: dua orang tertukar ID. Mulai dari 20–30 (pixel, untuk video 720p) lalu sesuaikan.
- **Untuk punch-in yang mulus:** pakai `obj.estimate` (posisi hasil Kalman filter) sebagai pusat crop, bukan posisi deteksi mentah — hasilnya jauh lebih stabil dan tidak bergetar.
- **ReID butuh embedding appearance** dan menambah beban komputasi; aktifkan hanya kalau orang sering tertutup/keluar-masuk frame.
- **Demo & contoh:** folder `demos/` di repo (YOLOv7, YOLOv5, YOLOv4, Detectron2, AlphaPose, OpenPose, YOLOPv2, YOLO-NAS) — mayoritas butuh GPU untuk detectornya, Norfair sendiri jalan di CPU.
- **Docs resmi:** https://tryolabs.github.io/norfair/ — panduan getting started dan referensi API.
- **Lisensi BSD** — lebih permisif dibanding tracker GPL seperti SORT/DeepSORT, aman untuk konten komersial.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — norfair 2.1.1 (pip, venv utama). Tracker OK: 1 objek terdeteksi di frame 1, ID sama di frame 2 dengan posisi terhaluskan. CATATAN: `Detection` WAJIB diberi `scores` — tanpa scores, tracker mengembalikan 0 objek.
