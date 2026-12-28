# Supervision — SKILL

> Toolkit Roboflow untuk bekerja dengan hasil deteksi computer vision: struktur `Detections`, annotator, dan utilitas dataset. Lem visual antara model deteksi dan gambar/video beranotasi.

- **Sumber:** https://github.com/roboflow/supervision
- **Versi di folder ini:** 0.32.0 (dari `pyproject.toml`)
- **Lisensi:** MIT (`LICENSE.md`)
- **Bahasa:** Python (butuh Python ≥ 3.10)
- **Dipakai di postingan:** @e1genqq — "GTA 6 clips studio in 22 repos"

## Apa fungsinya

Supervision menyediakan building block standar di atas model deteksi/segmentasi apa pun:

- **`sv.Detections`** — satu struktur data untuk bounding box, mask, class, confidence, dan tracker ID, apa pun model sumbernya (Ultralytics/YOLO, Transformers, MMDetection, RF-DETR, Roboflow Inference).
- **Annotators** — gambar box, label, mask, trace/jejak, blur, halo, dll. di frame dengan sekali panggil (`BoxAnnotator`, `LabelAnnotator`, `TraceAnnotator`, `MaskAnnotator`, `BlurAnnotator`, `ColorAnnotator`, ...).
- **Konektor model** — `Detections.from_ultralytics()`, `from_inference()`, `from_transformers()`, `from_mmdetection()`, dsb.
- **Utilitas video & dataset** — `sv.VideoInfo`, `sv.get_video_frames_generator()`, `sv.process_video()`, `sv.LineZone` / `PolygonZone` (hitung objek yang melewati garis/area), `sv.ByteTrack` (tracking), dataset loader & splitter, evaluasi (confusion matrix, mAP).
- **Smoothing & filtering** — filter deteksi per class/confidence, `DetectionsSmoother`, NMS.

Intinya: model deteksi mengeluarkan output mentah yang formatnya beda-beda; supervision menyeragamkannya jadi `Detections`, lalu memudahkan menggambar hasilnya ke video.

## Kapan dipakai (pipeline pengguna)

Pipeline editing otomatis **VOD → cari reaksi → potong → punch in → caption → kirim**:

| Tahap | Peran supervision |
|---|---|
| Cari reaksi | `Detections` dari YOLO/RF-DETR → filter class `person` + confidence → tahu kapan & di mana ada orang/wajah di frame |
| Potong | `LineZone`/`PolygonZone` atau logika frame-ke-frame untuk menandai segmen yang mengandung reaksi |
| Punch in | Bounding box orang → koordinat crop untuk zoom (dipakai bareng OpenCV) |
| Caption/visual | `BoxAnnotator` + `LabelAnnotator` untuk menandai subjek di preview/draft; `TraceAnnotator` untuk jejak gerakan |
| Tracking antar frame | `sv.ByteTrack` memberi ID stabil per orang supaya crop tidak lompat-lompat |

Supervision **bukan model deteksi** — dia butuh model (mis. YOLO via Ultralytics) sebagai sumber deteksi. Pasangannya di grup ini: OpenCV (baca/tulis frame) + norfair (tracking alternatif).

## Cara pakai minimal

### 1. Instal

```bash
pip install supervision
```

### 2. Deteksi + gambar box di gambar (contoh README: RF-DETR)

```python
import supervision as sv
from PIL import Image
from rfdetr import RFDETRSmall

image = Image.open("frame.jpg")
model = RFDETRSmall()
detections = model.predict(image, threshold=0.5)
print(len(detections))  # jumlah objek terdeteksi
```

### 3. Annotate frame OpenCV

```python
import cv2
import supervision as sv

image = cv2.imread("frame.jpg")
# detections: sv.Detections dari model apa pun
box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()
annotated = box_annotator.annotate(scene=image.copy(), detections=detections)
annotated = label_annotator.annotate(scene=annotated, detections=detections)
cv2.imwrite("annotated.jpg", annotated)
```

### 4. Olah video frame demi frame + tracking

```python
import supervision as sv

video_info = sv.VideoInfo.from_video_path("vod.mp4")
tracker = sv.ByteTrack()
box_annotator = sv.BoxAnnotator()

def callback(frame, index):
    detections = model(frame)  # model apa pun -> sv.Detections
    detections = tracker.update_with_detections(detections)
    return box_annotator.annotate(scene=frame, detections=detections)

sv.process_video(
    source_path="vod.mp4",
    target_path="annotated.mp4",
    callback=callback,
)
```

### 5. Hitung orang yang melewati garis (zone counting)

```python
import supervision as sv

line_zone = sv.LineZone(start=sv.Point(0, 300), end=sv.Point(640, 300))
# di tiap frame: detections = tracker.update_with_detections(detections)
# line_zone.trigger(detections) -> in_count / out_count
```

## Catatan buat pengguna

- **Butuh model deteksi terpisah.** Supervision sendiri tidak mendeteksi apa pun. Untuk pipeline reaksi, pasangan paling gampang: `pip install ultralytics` (YOLO) lalu `Detections.from_ultralytics()`.
- **Kelas yang dicari:** untuk "cari reaksi", filter `detections[detections.class_id == 0]` (class `person` di COCO) + confidence ≥ 0.5, lalu lihat perubahan ukuran/posisi box antar frame sebagai sinyal reaksi/gerakan.
- **ByteTrack bawaan sudah cukup** untuk ID orang yang stabil antar frame; norfair (repo sebelah) adalah alternatif tracking yang lebih bisa dikustom.
- **Jangan annotate video final.** Annotator berguna untuk preview/debug dan konten "behind the scenes"; untuk klip Reels/TikTok final, matikan annotator dan pakai box hanya sebagai koordinat crop/punch-in.
- **Contoh lengkap:** folder `examples/` dan `demo.ipynb` di repo ini; dokumentasi API di https://supervision.roboflow.com/
- **Roboflow Inference butuh API key** — tidak diperlukan untuk pemakaian lokal dengan YOLO/RF-DETR; jangan masukkan key apa pun ke repo ini.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — supervision 0.32.0 (pip, venv utama). `Detections` + `BoxAnnotator` OK (kotak digambar di frame, shape benar). CATATAN: butuh numpy 2.x — sempat GAGAL dengan numpy 1.26.4 (bekas downgrade deepfilternet) karena scipy 1.18 memanggil `np.long`; pulih setelah numpy dikembalikan ke 2.5.5.
