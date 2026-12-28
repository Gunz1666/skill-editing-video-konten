# Rialo Stickman Explainer

Skill membuat video explainer stick figure gaya contoh @EnjelSun 20 Dec 2026 tentang Rialo REX, dipelajari frame demi frame atas perintah pengguna "kita harus bisa membuat sama persis". Tool asli tidak disebut di postingan, tidak ada watermark, jadi resep ini inferensi dari bukti visual, bukan klaim tool tertentu.

## Spesifikasi
- 16:9, 29 detik, animasi 2D vektor flat stick figure explainer.
- Latar off-white krem, garis hitam, satu aksen teal/turquoise, tipografi sans-serif tebal.
- Tokoh utama stick figure kepala bulat mata titik, dasi kupu-kupu teal, kacamata hitam di akhir.
- Figuran 2 sampai 3 orang identik bertopi baseball hitam sebagai penonton/paparazi pengintip.
- Subtitle pil gelap bawah tengah, teks putih tebal, highlight teal kata demi kata mengikuti narasi.
- Voice over membaca 5 baris narasi, musik latar ringan. Audio contoh tidak terverifikasi pendengaran, ini inferensi dari highlight karaoke.
- Transisi cut selaras subtitle, elemen masuk beranimasi, fade abu-abu di akhir. Tanpa watermark.

## Storyboard 5 segmen
1. Tokoh duduk di meja laptop melambai. Papan gantung PUBLIC LEDGER LIVE turun dengan kabel, baris wallet, balance, salary, therapist, emergency socks muncul satu satu, baris terakhir disorot teal. Tiga figuran menatap pakai teropong/kamera, balon bicara kaget soal socks. Tokoh berdiri menunjuk kaget.
2. Push in ke laptop, dokumen dolar diintip figuran, label PRIVATE. Latar vignette spotlight gelap, tokoh berlutut memohon mengangkat dokumen PRIVATE.
3. Latar sunburst teal pucat, logo Rialo hitam besar, pil judul Rialo Extended Execution REX. Dokumen terbungkus gelembung bercahaya, figuran garuk kepala tanda tanya.
4. Header REX confidential computation. Easel layar gembok teal roda gigi berputar, gelembung sensitive inputs, teks computing, kotak RESULT centang verified result. Tokoh duduk santai mug berasap lalu bersiul, figuran frustrasi, kaca pembesar, menyerah, terkapar topi lepas.
5. Tokoh berjalan percaya diri kacamata hitam, figuran paparazi memotret. Teks kinetik Privacy where it matters lalu Verifiability where it counts. End card disclaimer kecil, logo Rialo bercahaya teal, tagline Rethink. Rebuild. Rialo., tokoh mempresentasikan logo, fade abu-abu.

## Narasi 5 baris
Transparansi blockchain bagus sampai semua orang membaca info privat. Minta sedikit privasi. Kenalkan Rialo REX untuk confidential computation dengan verifiability. Info sensitif terlindungi, hasil tetap terverifikasi. Privacy dan transparency tidak harus bermusuhan di Rialo.

## Cara buat di VM
- Gambar tiap adegan sebagai vektor flat dari kode (Python PIL terbukti) supaya garis, warna, teks persis, bukan AI gambar yang meleset.
- Animasi masuk elemen, papan turun, roda gigi berputar, teks kinetik, highlight subtitle karaoke sinkron voice over.
- Voice over Inggris gratis pakai gTTS (Edge TTS pernah ketahan jaringan VM), tempo disesuaikan per segmen. Musik latar ringan disintesis lokal.
- Render FFmpeg 1920x1080 24fps, cek frame tiap segmen dan audio tidak silent sebelum kirim.
- Logo Rialo asli dari aset brand di workspace, jangan logo AI. Kata testnet tidak pernah muncul di gambar/video Rialo.

## Pakai buat video YouTube (perintah pengguna 21 Dec 2026)
- Skill ini disimpan khusus buat membuat video YouTube gaya stickman explainer ini.
- Format YouTube 16:9 1920x1080, hook masalah di 3 detik pertama, satu topik satu video, narasi per segmen 5 sampai 6 detik, subtitle karaoke selalu ada biar tetap kebaca tanpa suara.
- Topik boleh diganti (fitur Rialo lain atau topik explainer lain) tapi gaya tetap: krem, garis hitam, satu aksen warna, tokoh dasi kupu-kupu, figuran bertopi, end card logo dan tagline.
- Contoh jadi pertama: workspace/your_files/video-rialo-rex/rialo-rex-stickman.mp4, 29 detik, terverifikasi frame dan audio 21 Dec 2026, belum diposting.
