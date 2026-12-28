# Engine 3D Shorts, skill konten pengguna

Dibangun 17 Desember 2026 dari pelajaran Segment Zero dan TypeMotion. Dipakai untuk konten kita, bukan dijual, bukan menjiplak aset mereka.

## Kapan dipakai
Konten animasi 3D faceless yang harus persis sama setiap render: Lampu Jalan versi 3D, cerita pendek, penjelasan, konten IG, FB Pro, YouTube Shorts. Pilih engine ini bila ketepatan dan konsistensi lebih penting daripada fotorealisme. AI video hanya bila gerakan organik memang dibutuhkan, dengan peringatan hasil tidak bisa dijanjikan persis.

## Mesinnya
Folder ~/workspace/engine-3d-shorts/. Baca README.md di folder itu sebelum membuat video.
Isi: src/scene.js cahaya dan renderer, src/camera.js kamera keyframe, src/materials.js palet dan 4 langit, src/props.js 10 props primitif, src/characters.js 2 karakter, src/timeline.js babak per detik, src/text.js teks besar dan subtitle, src/cinematic.js preset sinematik.
Render headless Chromium plus ffmpeg, vertikal 1080x1920 30fps, gratis, deterministik. Bukti 17 Desember 2026 contoh kereta 600 frame identik dua render, contoh sinematik 540 frame identik dua render.

## Tiga teknik sinematik wajib
1. Golden hour, cahaya sore rendah, bayangan panjang.
2. Depth of field, latar kabur, fokus ke tokoh.
3. Foreground, benda lewat dekat kamera, gambar punya kedalaman.
Arahan satu kalimat per adegan, contoh tokoh aksi tempat, golden hour, low angle, slow tracking shot, foreground benda. parseArahan di src/cinematic.js mengenali arahan itu termasuk padanan Indonesianya.

## Cara buat video baru
Salin file di scenes, ganti babak, kamera, objek, teks besar kata kunci kuning, subtitle terbaca tanpa suara. Tambah suara terpisah pakai ffmpeg seperti Lampu Jalan. Cek ffprobe dan frame tiap babak sebelum kirim ke pengguna. Jangan posting sebelum pengguna setuju.
Aturan konten pengguna tetap berlaku: tempat tiap video beda, kena audiens Indonesia, caption manusia tanpa AI slop, tanpa dash panjang, tanpa 168, tanpa gunz di video Lampu Jalan.

## Kekurangan jujur
Gaya 3D flat sederhana, bukan fotorealistik. Render lambat di VM, sekitar 5 sampai 8 menit untuk 18 sampai 20 detik. Suara terpisah.
