---
name: youtube-agent-skill
description: 11 skill YouTube (naskah+hook, judul+thumbnail, edit, komen, jadwal, viral, retensi, shorts, seo, chapters, audit) + 6 skrip Python lokal tanpa API key. Sumber repo MIT Jakeschincariol/youtube-agent-skill, dipelajari dari Reel FB Muhammad Arya Senna 22 Des 2026, terverifikasi aman dan jalan di VM.
---

# YouTube Agent Skill

Sumber: https://github.com/Jakeschincariol/youtube-agent-skill (MIT, 10,9k bintang saat dicek 22 Des 2026). Isi asli repo ada di folder ini: `skills/yt-*/SKILL.md` plus skrip Python lokal, `templates/voice.md`, README, LICENSE. Skrip sudah dicek: hanya baca file lokal, tidak ada network, subprocess, eval, atau kirim data.

## 11 skill

- `yt-script` naskah dari 21 rumus hook, hook dinilai `hookscore.py` sebelum rekaman
- `yt-package` judul + teks thumbnail dicek sebagai satu pasangan, `title.py`
- `yt-edit` transkrip jadi daftar potong KEEP/CUT per detik, `deadair.py`
- `yt-comment` pilah komentar dan siapkan balasan sesuai voice
- `yt-plan` jadwal upload sesuai kapasitas jam, anti burnout
- `yt-viral` bongkar rumus video outlier di niche, `swipe.py`
- `yt-retention` bedah retensi per menit dari ekspor YouTube Studio, `retention.py`
- `yt-shorts` skrip Shorts maksimal 60 detik
- `yt-seo` deskripsi dan query pencarian
- `yt-chapters` timestamp bab tervalidasi, `chapters.py`
- `yt-audit` audit channel dan satu perbaikan utama

## Cara pakai di VM

Baca `skills/<nama>/SKILL.md` yang relevan lalu ikuti. Skrip jalan langsung:

```bash
python3 skills/yt-script/hookscore.py --hook "hook kamu"
python3 skills/yt-package/title.py --title "Judul" --thumb "TEKS THUMB"
```

Catatan jujur: penilai hook dan judul dituning untuk bahasa Inggris, skor hook Indonesia cenderung rendah. Pakai sebagai pengingat struktur, bukan vonis. Untuk Lampu Jalan tetap aturan pengguna yang menang: satu lapis teks bawah, hook nampar, satu hadist dibahas dalam, tanya sebelum upload.
