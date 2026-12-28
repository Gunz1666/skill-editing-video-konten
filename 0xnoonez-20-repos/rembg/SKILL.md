# rembg

> Skill ini ditulis sendiri dari README repo danielgatis/rembg (clone 2026-11-21).
> Sumber: https://github.com/danielgatis/rembg
> Lisensi: MIT. Bahasa: Python. Butuh Python >= 3.11 dan < 3.14.

## Apa fungsinya

rembg menghapus latar belakang gambar secara lokal dengan model ONNX.
Bisa dipakai sebagai CLI, library Python, server HTTP, atau Docker.
Output berupa PNG dengan alpha channel, jadi subjeknya langsung siap
ditempel ke desain, thumbnail, atau frame video.

## Kapan dipakai

- Hapus background foto produk, potret, atau objek untuk konten dan desain.
- Siapkan aset transparan untuk dashboard, cover, atau komposisi video.
- Proses banyak gambar sekaligus dari satu folder.
- Sajikan sebagai API lokal untuk alat lain.

## Cara pakai minimal

Instal varian CPU beserta CLI (tanpa API key, tanpa akun):

```bash
pip install --user --break-system-packages "rembg[cpu,cli]"
```

Hapus background satu file:

```bash
rembg i input.png output.png
```

Tanpa jalur output, hasilnya ditulis di samping input sebagai
`input.out.png`. Model bawaan adalah `bria-rmbg`, bukan `u2net`.

Pilih model lain, misalnya yang ringan:

```bash
rembg i -m u2netp input.png output.png
```

Hanya ambil masknya saja:

```bash
rembg i -om input.png output.png
```

Rapikan tepi yang berhalo warna (murah, aman untuk batch):

```bash
rembg i -dc input.png output.png
```

Proses satu folder penuh:

```bash
rembg p path/to/input path/to/output
```

Pakai sebagai library Python:

```python
from rembg import remove

with open("input.png", "rb") as i:
    with open("output.png", "wb") as o:
        o.write(remove(i.read()))
```

Jalankan sebagai server HTTP lokal:

```bash
rembg s --host 127.0.0.1 --port 7000
```

## Model yang tersedia

Model lokal diunduh otomatis saat pertama dipakai dan disimpan di
`~/.rembg/models/`. Model bawaan `bria-rmbg` berukuran sekitar 1,02 GB
dan berjalan pada 1024x1024, jadi lebih lambat dari `u2net`.
Model `u2net` sekitar 170 MB dan lebih cepat dengan tepi yang lebih kaku.
Pilihan lain: `u2netp` (ringan), `u2net_human_seg` (manusia),
`isnet-general-use`, `isnet-anime`, `birefnet-general`,
`birefnet-portrait` (potret, pasangkan dengan `-dc`),
`birefnet-general-lite`, dan `sam` (butuh prompt titik atau kotak).
Model `withoutbg` dan `atlascloud` adalah API cloud berbayar dan butuh
API key, jadi jangan dipakai untuk pemakaian lokal tanpa kunci.

Perhatian lisensi model: bobot model punya lisensinya sendiri di luar
lisensi MIT rembg. `bria-rmbg` (RMBG-2.0) butuh perjanjian berbayar
untuk pemakaian komersial. Cek lisensi tiap model sebelum dipakai
untuk pekerjaan komersial.

## Variabel lingkungan yang berguna

- `REMBG_HOME`: lokasi penyimpanan model, bawaan `~/.rembg`.
- `OMP_NUM_THREADS`: jumlah thread ONNX Runtime saat inferensi.
- `MODEL_CHECKSUM_DISABLED=1`: pakai file `.onnx` sendiri tanpa
  rembg mengunduh ulang yang asli.

## Catatan pribadi buat pengguna

- Ini alat yang paling langsung nyambung dengan kerja kontenmu:
  foto produk atau potret bisa jadi PNG transparan dalam satu perintah,
  lalu dipakai di OpenDesign atau sebagai aset Motionite.
- Untuk potret orang, mulai dari `birefnet-portrait` dengan `-dc`
  kalau rambutnya berhalo warna latar.
- Untuk batch thumbnail atau aset toko, `rembg p` dengan model
  `u2netp` paling cepat dan cukup rapi untuk tepi yang keras.
- Untuk video, potong frame dulu dengan FFmpeg lalu pakai subcommand
  `b`, atau proses frame demi frame dengan `rembg p`.
- Jangan pakai model cloud `withoutbg` atau `atlascloud` kalau tidak
  ada API key, model lokal sudah cukup untuk kebutuhan harian.

## Status verifikasi di VM ini (2026-11-21)

- Repo di-clone `--depth 1` dari GitHub dan `.git` dihapus.
- TERINSTAL & TERVERIFIKASI: `pip install "rembg[cpu,cli]"` di venv
  `~/rembg-venv` (Python 3.12.3) — rembg **2.0.87**,
  onnxruntime 1.32.0. Uji jalan: `rembg i -m u2netp test-input.png
  test-output.png` exit 0 dalam ~26 detik.
- Bukti: `test-input.png` (400x400 RGB, 2.228 byte, lingkaran merah +
  kotak biru di latar putih) dan `test-output.png` (400x400 RGBA,
  12.985 byte) di folder ini. Cek PIL: 119.953 piksel transparan
  penuh dari 160.000, alpha sudut (0,0) = 0, alpha tengah (200,200)
  = 254 — latar putih terhapus, subjek tersisa.
- Model yang terunduh: `u2netp` 4,57 MB
  (`~/.rembg/models/u2netp/u2netp.onnx`). Model bawaan `bria-rmbg`
  TIDAK terunduh: percobaan unduh 1,02 GB dari GitHub Releases
  berjalan ~200 kB/s (ETA ~80 menit), dihentikan di 72 MB dan file
  parsialnya dibersihkan. Jadi uji memakai `u2netp`, bukan model
  default — itu penyimpangan dari rencana awal, dicatat di sini
  dengan jujur. Kalau nanti butuh `bria-rmbg`, unduh saat koneksi
  lebih cepat atau ambil file `.onnx`-nya langsung; ingat lisensi
  BRIA-nya butuh perjanjian berbayar untuk pemakaian komersial.
