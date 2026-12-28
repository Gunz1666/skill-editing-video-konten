# Motion Design Skill

- **Nama:** motion-design (Motion Design Skill)
- **Sumber:** https://github.com/LottieFiles/motion-design-skill
- **Pembuat:** LottieFiles
- **Lisensi:** MIT
- **Tanggal disimpan:** 2026-11-23
- **Ukuran folder:** 256K (clone `--depth 1`)

## Deskripsi

Skill prinsip motion design universal untuk AI agent — philosophy-first, implementation-agnostic. Mengajarkan agent berpikir seperti motion director: memilih timing, easing, koreografi, dan emosi sebelum menulis kode animasi. Berisi 12 prinsip animasi Disney yang diadaptasi untuk UI, tiga pilar filosofi, 4 arketipe motion personality, pemetaan emosi → gerakan, dan resep pola siap pakai. Bekerja dengan sistem animasi apa pun (CSS, Framer Motion, GSAP, Lottie, Spring, Motion).

## Isi folder

Konten skill lengkap tersimpan di `skills/motion-design/`:

- `SKILL.md` — instruksi utama (< 500 baris): checklist 8 langkah, tabel durasi/easing, panduan pemilihan properti
- `director/` (8 file) — filosofi: `core-philosophy.md`, `decision-framework.md`, `disney-principles.md`, `motion-personality.md`, `emotion-mapping.md`, `choreography.md`, `narrative-structure.md`, `context-adaptation.md`
- `patterns/` (4 file) — resep: `entrance-exit.md`, `state-feedback.md`, `ambient-continuous.md`, `multi-element.md`
- `reference/` (5 file) — tabel lookup: `timing-easing-tables.md`, `property-selection.md`, `quality-checklist.md`, `troubleshooting.md`, `export-and-render.md`

## Cara pakai

Pasang di agent (Claude Code, Cursor, Codex, Copilot, dll.):

```bash
npx skills add LottieFiles/motion-design-skill
```

Lalu minta agent dengan bahasa biasa, contoh:

```
Add a playful entrance animation to these card components
```

```
Create a loading → success → error state transition for this form submit button
```

```
Choreograph the entrance sequence for this dashboard — hero chart first, then stats cards, then sidebar
```

```
Review my animation code and suggest improvements based on motion design principles
```

Untuk export file render (MP4, GIF, WebM, dotLottie, Lottie JSON), skill ini menyarankan Creator MCP dari LottieFiles — lihat `reference/export-and-render.md`. Itu layanan LottieFiles (butuh koneksi MCP, bukan API key lokal).

## Status verifikasi

**DOKUMENTASI SAJA (konten skill lengkap tersimpan)** — repo berhasil di-clone `--depth 1` dan seluruh file skill (SKILL.md + 17 file pendukung) ada di folder ini, terverifikasi lewat pembacaan file. Skill ini berupa instruksi teks, jadi tidak ada instalasi/build yang perlu dijalankan; belum diuji pemakaiannya di dalam proyek animasi nyata. Tidak butuh API key.

## Yang masih butuh

- Uji nyata: minta agent memakai skill ini untuk satu animasi (mis. entrance kartu Mra News) dan nilai hasilnya.
- Opsional: Creator MCP kalau pengguna mau export MP4/GIF/Lottie langsung dari agent.
