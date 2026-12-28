---
name: stickman-video-tahiep
description: Fork lama Stickman Video Director dengan tambahan review naskah via API LLM (butuh API key) dan voice lokal CIT. Dilewati karena duplikat versi doorlessai yang lebih baru.
---

# Stickman-Video (tahiep2012)

- Sumber: https://github.com/tahiep2012/Stickman-Video
- Lisensi: MIT (file LICENSE ada, pemegang sama dengan Stickman Video Director)
- Stars: tidak terverifikasi (GitHub API rate-limit saat audit); commit terakhir diperiksa: abe7789, 2026-11-29
- Verdict: **DILEWATI — duplikat/fork lama**

## Alasan lewati
Isi intinya sama dengan doorlessai/stickman-video-director (skill directing-stickman-videos, gaya A/B) tetapi lebih tua (774 file vs 2.831) dan tidak punya pengembangan B6–B10 terbaru. Tambahannya: `scripts/review_script_ai.py` yang membaca CRITIC_API_KEY/OPENAI_API_KEY dari .env dan mengirim naskah ke base URL API (berpotensi berbayar + data keluar), serta `generate_voice_cit.py` ke server voice lokal 127.0.0.1:8001. Keduanya tidak dibutuhkan; pakai versi doorlessai.

## Catatan keamanan (diperiksa 18 Des 2026)
- Tidak ada curl|sh/binary/panen kredensial tersembunyi; pemakaian API key bersifat eksplisit di .env.example dan script review. Tetap jangan masukkan API key apa pun ke fork ini.
- Tidak dites karena dilewati.
