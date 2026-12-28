# Editroom — Skill

> **Status verifikasi (25 Nov 2026): LULUS cek keamanan, GAGAL jalan di VM Linux ini.**
> Editroom adalah editor video **Mac-only**. Tidak bisa diinstal/dijalankan di VM Linux
> ini (x86_64, tanpa Xcode/Swift), dan tidak ada versi Windows/Linux.
> Skill ini disimpan sebagai referensi + panduan pemakaian di Mac, dan sebagai
> daftar tool MCP-nya yang bisa ditiru alurnya di Linux (pakai FFmpeg/Remotion).

## Apa itu Editroom

- Video editor gratis, open source, 23 MB (situs) / DMG rilis ±11,5 MB, ~7,5 MB app.
- Pembuat: **Robbie Tilton** (@robbietilton), repo **robbietilton/Editroom**,
  dibuat 16 Nov 2026, lisensi **MIT** (Copyright 2026 Wonder Assembly LLC).
- Situs: https://robbietilton.com/editroom
- Repo: https://github.com/robbietilton/Editroom
- Versi saat dipelajari: **1.0.3** (build 4, rilis 25 Nov 2026 06:33 UTC,
  commit `5386a68`, 373 commit, 279 stars, 45 fork saat dicek 25 Nov 2026).
- Rilis: v1.0 (24 Nov 14:54 UTC), v1.0.1, v1.0.2, v1.0.3 (25 Nov 06:33 UTC).
- Bahasa: Swift 5.0, Xcode project (`Editroom.xcodeproj`, scheme `Editroom`).
- FFmpeg 9.1 (LGPL 2.1) disertakan sebagai program terpisah di `Vendor/ffmpeg/`
  — hanya untuk membuka format yang tidak bisa dibuka macOS (MXF, MKV, WebM…).
  Update via Sparkle (MIT).

## Syarat (dari README — keras, tidak bisa dinegosiasi)

- **macOS 14 atau lebih baru, di Mac Apple silicon (arm64).**
- Magic opsi **Local** butuh Apple Intelligence (macOS 26+).
- Magic opsi Claude/ChatGPT butuh aplikasi Claude, atau ChatGPT/Codex, login ke plan masing-masing.
- Build dari source butuh **Xcode 26+**.

## Cek keamanan (dilakukan 25 Nov 2026 — LULUS)

- Repo publik `robbietilton/Editroom`, clone `--depth 1` = 18 MB, 122 file
  (74 Swift, 21 PNG, 6 HTML, 4 shell script, sisanya plist/json/md).
- `LICENSE` MIT, cocok dengan klaim situs.
- Script diperiksa satu per satu: `scripts/build-ffmpeg.sh` hanya `curl`
  tarball resmi `ffmpeg.org` lalu build dengan `--disable-network`,
  `--enable-protocol=file,pipe`; `release.sh`/`publish.sh` hanya
  xcodebuild + codesign + notarytool + `gh release` (butuh sertifikat
  Developer ID — tidak relevan untuk pemakaian); `make-icon.sh` hanya
  `sips`; `.githooks/pre-commit` justru **memblokir** commit berisi API key.
- Grep jaringan di source Swift: hanya `http://127.0.0.1:47920/mcp`
  (server MCP lokal), link unduh `claude.ai/download` / `chatgpt.com/download`,
  link rilis GitHub, dan `ffmpeg.org`. Tidak ada host aneh, tidak ada
  exfiltrasi, tidak ada blob biner mencurigakan kecuali `Vendor/ffmpeg/ffmpeg`
  (Mach-O arm64, 4,4 MB — sesuai dokumentasi).
- Tidak ada akun yang dibuat, tidak ada pembayaran, tidak ada upload.

## Verifikasi instal di VM Linux ini (nyata, 25 Nov 2026)

| Uji | Hasil |
|---|---|
| `which xcodebuild swift clang` | **tidak ada** — VM ini tidak punya toolchain Apple |
| DMG v1.0.3 diunduh dari GitHub Releases | 11.585.741 byte, `file` = "zlib compressed data" (DMG Apple) — **tidak bisa dipasang/dijalankan di Linux** |
| `repo/Vendor/ffmpeg/ffmpeg -version` | `cannot execute binary file: Exec format error` — biner Mach-O arm64, VM x86_64 |
| Build dari source (`xcodebuild`) | mustahil di Linux (butuh macOS + Xcode 26) |

**Kesimpulan: Editroom TIDAK bisa dipakai di VM ini. Hanya di Mac Apple silicon.**

## Fitur (dari README + situs)

- Edit: 4K realtime tanpa proxy, semua format (iPhone/Canon/Sony/Nikon/Fuji,
  MXF/MKV/WebM), marker + in/out, split/ripple delete/close gaps/detach audio/
  duplicate/freeze frame/reverse, text & solids, multi-track, shortcut bisa diedit.
- Color: LUT sendiri atau look bawaan, exposure/contrast/white balance/saturation,
  copy-paste grade antar klip.
- Speed & transisi: speed ramp, dissolve/dip to black/wipe, fade gambar+suara
  dengan pilihan kurva. Animated Zooms (v1.0.3): zoom in/out di Transform › Scale.
- Audio: cut to the beat (potongan otomatis mengikuti beat musik), solo/mute/level
  per track, meter + waveform, samakan level antar klip.
- Export: target loudness (-14 LUFS dll), export vertikal/persegi/portrait
  dengan pilihan bagian frame yang dipertahankan.
- Find any moment: cari isi shot (orang/tempat/benda: beach, car, night,
  laughing, dog…), semua klip ditranskrip jadi bisa dicari dari yang diucapkan.
- Auto captions: caption kata per kata dari ucapan, mengikuti setiap potongan.

## Cara editing otomatis — 2 jalur

### Jalur A — Magic (di dalam aplikasi, prompt bahasa alami)

1. Buka proyek di Editroom (Mac), import klip ke Library.
2. Klik Magic, ketik permintaan, contoh dari README:
   > "Make an intro montage from the best moments. Cut to the beat.
   > Slow-mo on @birthday-party when cake is thrown and add a title at 0:15"
3. Sebut klip dengan `@nama-klip`, atau arahkan playhead dengan `@playhead`.
4. Pilih siapa yang mengerjakan:
   - **Claude** — pakai plan Claude kamu, lewat aplikasi Claude.
   - **ChatGPT** — pakai plan ChatGPT kamu, lewat ChatGPT/Codex.
   - **Local** — sepenuhnya di Mac dengan model on-device Apple
     (Apple Intelligence, macOS 26+), tidak ada yang dikirim ke mana-mana.
5. Setiap edit Magic bisa di-undo.

### Jalur B — MCP server (agen AI mengedit timeline langsung)

- Editroom menjalankan **built-in MCP server di `http://127.0.0.1:47920/mcp`**
  (Streamable HTTP, hanya menerima host 127.0.0.1/localhost — tidak terbuka ke internet).
- Aktifkan di **Settings › Magic** — hubungkan Claude / ChatGPT, **tanpa API key**.
- Agen mendapat kursor sendiri di timeline dan bisa memanggil tool MCP
  (daftar lengkap di `repo/Editroom/MCP/MCPTools.swift`, ~35 tool):

| Kelompok | Tool |
|---|---|
| Baca | `get_project`, `list_media`, `get_transcript`, `look_at_media`, `get_frame`, `search_media`, `analyze_media`, `export_status` |
| Masukkan | `import_media`, `download_media` (hanya audio bebas lisensi, wajib cantumkan sumber + lisensi), `add_clip`, `add_title`, `add_track`, `add_solid` |
| Edit | `move_clip`, `trim_clip`, `split_clip`, `delete_clips`, `duplicate_clip`, `freeze_frame`, `reverse_clip`, `detach_audio`, `set_speed`, `set_speed_ramp`, `set_transition`, `set_marker`, `delete_markers`, `set_in_out`, `set_transform`, `set_title_style`, `set_solid_color` |
| Suara & warna | `set_audio` (gain dB, fade in/out), `set_grade` (look/.cube, exposure, contrast, saturation, temperature, tint), `list_looks` |
| Caption | `set_captions` (ukuran, posisi, highlight kata per kata, edit kata) |
| Otomatis | **`auto_edit`** — membangun satu potongan utuh dari Library sendiri: momen terbaik, potong mengikuti beat lagu bila ada, diberi judul. Mengganti isi timeline (satu undo mengembalikan). |
| Lain | `set_sequence` (lebar/tinggi/fps), `playback`, `history` (undo/redo), `note_media`, `save_project`, `export` |

- Contoh alur agen (MCP): `list_media` → `analyze_media` tiap klip →
  `get_transcript` (bila ada ucapan) → `auto_edit` atau susun manual
  (`add_clip` → `trim_clip` → `set_speed_ramp` → `set_transition` →
  `set_grade` → `set_captions`) → `export`.
- Catatan keamanan dari source: Magic melarang agen memanggil
  `auto_edit`, `import_media`, `save_project` lewat jalur tertentu
  (`MagicAgent.swift:502`) — auto-edit penuh hanya lewat MCP langsung.

## Cara instal (di Mac)

1. Unduh rilis terbaru dari https://github.com/robbietilton/Editroom/releases
   → buka DMG → drag Editroom ke Applications.
   Atau build dari source: buka `Editroom.xcodeproj`, jalankan scheme `Editroom`
   (butuh Xcode 26+).
2. Update otomatis lewat Editroom › Check for Updates (Sparkle).

## Untuk video karakter / Mra (penilaian jujur)

- **Di VM Linux ini: TIDAK BISA.** Editroom Mac-only; pengguna tidak punya Mac
  (HP Redmi 12, VM Linux). Jangan buang waktu mencoba menjalankannya di sini.
- **Bila suatu saat ada Mac Apple silicon:** bisa dipakai untuk mengedit
  klip-klip Flow 8 detik karakter secara otomatis — gabung klip, potong ke beat,
  slow-mo, grade konsisten, caption, export vertikal 9:16. Caranya: import
  semua klip 8 detik ke Library → Magic prompt atau `auto_edit` via MCP →
  cek hasil → export. Editroom **bukan generator video** — ia tidak membuat
  wajah/gerakan baru, hanya memotong dan merangkai klip yang sudah ada,
  jadi konsistensi wajah karakter tetap ditentukan oleh klip sumbernya (Flow).
- **Alternatif yang jalan di VM Linux ini (sudah ada):** FFmpeg 8.1.2
  (concat klip 8 detik, crossfade, grading via filter), Remotion, OpenCut,
  dan skill `wangp-freevideo` / `dawei38-4-repos`. Untuk auto-edit di Linux,
  tiru alur MCP Editroom: analisis klip → pilih momen terbaik → concat +
  transisi + grade + caption dengan FFmpeg — bukan dengan Editroom.
- Jangan upload foto/video karakter ke layanan luar untuk editing ini;
  Editroom sendiri lokal (Local Magic + MCP localhost), tapi Claude/ChatGPT
  Magic mengirim permintaan lewat plan masing-masing.

## Batasan

- Mac Apple silicon + macOS 14+ saja; Local Magic butuh macOS 26 + Apple Intelligence.
- Claude/ChatGPT Magic butuh plan berbayar masing-masing (bukan gratis).
- Proyek masih sangat baru (rilis 1.0 tanggal 24 Nov 2026, 279 stars saat dicek) —
  fitur bisa berubah cepat; cek rilis terbaru sebelum mengandalkan satu tool MCP.
- `download_media` hanya untuk audio bebas lisensi, bukan untuk mengunduh video orang.
