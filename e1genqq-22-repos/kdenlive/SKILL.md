# kdenlive — Kdenlive

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini. Dokumen ini ditulis dari README resmi repo (diambil sebagai teks biasa, 21 Nov 2026). Kdenlive adalah aplikasi desktop — tidak bisa dijalankan di VM tanpa desktop.

- **Repo:** https://github.com/KDE/kdenlive (pengembangan utama di KDE Invent: https://invent.kde.org/multimedia/kdenlive)
- **Situs:** https://kdenlive.org
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Cut and keyframe your final edit"
- **Lisensi:** GPL (open source)
- **Peran di pipeline:** **edit akhir manual** — potong, keyframe, dan poles hasil rakitan otomatis sebelum diunggah.

## Apa itu

Video editor gratis dan open source kelas profesional (Windows, macOS, Linux). Ditulis dalam C++ di atas framework MLT (mesin editing), GUI Qt + KDE Frameworks 6, efek video frei0r, efek audio LADSPA. Cocok dari edit keluarga sederhana sampai proyek kompleks.

## Kapan dipakai

- Final polish: setelah pipeline otomatis menghasilkan klip, buka di Kdenlive untuk potong halus, keyframe (mis. zoom/punch-in animasi), color grading, dan audio mixing.
- Edit multi-track dengan banyak lapisan video/audio.
- Kalau butuh editor gratis pengganti Premiere/DaVinci untuk pekerjaan manual.

## Cara pakai minimal

1. Unduh dari https://kdenlive.org (stable) — tersedia juga daily build eksperimental.
2. Import klip hasil pipeline → susun di timeline multi-track.
3. Potong dengan Razor tool, tambah keyframe untuk zoom/pan (punch-in), tambah efek/transisi.
4. Render (Project → Render) ke MP4 H.264 untuk TikTok/Reels/Shorts.

## Catatan buat pengguna

- Tidak bisa dijalankan di VM ini (butuh desktop + Qt). Dipakainya di PC/laptop.
- Proyek Kdenlive memakai MLT — framework yang sama dipakai Shotcut; skill MLT bisa dipakai di keduanya.
- Untuk alur otomatis: hasil editly/ffmpeg bisa langsung diunggah tanpa Kdenlive; Kdenlive hanya untuk sentuhan akhir manual kalau ada yang mau diperbaiki.
- Kontribusi kode lewat KDE Invent (GitLab KDE), bukan GitHub — mirror GitHub hanya salinan.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (repo TIDAK ter-clone — terblokir pemeriksaan risiko eksekusi). Editor video desktop C++ di atas MLT + Qt/KDE Frameworks 6 (pengembangan di KDE Invent). Tidak ada GUI di VM, jadi tidak dijalankan/di-build.
