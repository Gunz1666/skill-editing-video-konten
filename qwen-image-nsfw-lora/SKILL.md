# Qwen Image 2.1 NSFW LoRA — demo Hugging Face Space

## Deskripsi
Demo browser gratis model gambar AI NSFW: Qwen Image 2.1 + LoRA NSFW f23gg. Sumber: postingan X DEATHLESS (@27_bishal), 29 Nov 2026 13:42 WIB (https://x.com/27_bishal/status/2126929674593001946). Space: https://huggingface.co/spaces/sexybaron69/nsfw-lora-qwen-image-2-1-demo (oleh sexybaron69, 46 like, "Not-For-All-Audiences", Gradio 6.32.0, commit terakhir 21 Nov 2026, jalan di ZeroGPU RTX Pro 6000 Blackwell).

## Cara kerja (diriset 30 Nov 2026, tanpa upload/generate/login)
- **Text-to-image SAJA — bukan image-to-image.** Tidak ada kolom unggah gambar referensi, tidak ada negative prompt, tidak ada pengaturan guidance/CFG. Jadi foto referensi karakter **tidak bisa dipakai langsung** — wajah harus dideskripsikan lewat prompt teks saja, konsistensi wajah tidak terjamin seperti edit dari foto.
- Input: checkbox "I am 18+ and will only generate fictional adult content" (wajib, kalau tidak generate ditolak); Prompt (1–4000 karakter); LoRA strength 0–1,5 (default 1,0); Steps 10–40 (default 30); Size: Square 1024×1024 (default), Landscape 1344×768, Portrait 768×1344, Quick 512×512; Seed (default -1 acak, seed yang dipakai ditampilkan).
- Model: base `Qwen/Qwen-Image-2.1`, adapter `f23gg/NSFW-LORA-Qwen-Image-2.1`, file `NSFW Qwen Lora.safetensors` (159 MB, repo total 160 MB, 42.429 unduhan bulan lalu).

## Gratis dan kuota (ZeroGPU, docs resmi HF)
- Gratis, tanpa pembayaran, login tidak diperlukan untuk membuka demo.
- Kuota ZeroGPU: tanpa login 2 menit/hari (prioritas Low), akun Free 5 menit/hari (Medium), PRO 40 menit/hari. Reset 24 jam setelah pemakaian GPU pertama.
- Biaya kuota per generate: `min(120, max(15, ceil(10 + steps × 0,8 × w×h / 1024²)))` detik. Perkiraan: 1024×1024/30 langkah ≈ 34 detik (tanpa login ≈ 3 gambar/hari, akun Free ≈ 8 gambar/hari); 512×512/30 langkah ≈ 16 detik.

## API (Gradio) — cara pakai dari VM
- Endpoint `/generate`, 6 parameter: prompt, adult_ok, strength, steps, size, seed. Mengembalikan filepath gambar + seed yang dipakai. 71 request tercatat saat dicek (63% sukses).
- Contoh (perhatikan: contoh di dialog pakai `adult_ok=False`, tapi app.py **menolak** kalau adult_ok tidak True — lewat API harus kirim `adult_ok=True`):
```python
pip install gradio_client
from gradio_client import Client
client = Client("sexybaron69/nsfw-lora-qwen-image-2-1-demo")
result = client.predict(
    prompt="...",
    adult_ok=True,
    strength=1.0,
    steps=30,
    size="Square 1024×1024",
    seed=-1,
    api_name="/generate",
)
```
- MCP server dimatikan di app.py (`mcp_server=False`).

## Aturan konten
- "Adults only. Fictional adult subjects only. No minors, no real or identifiable people, no non-consensual content. Prompts suggesting otherwise are blocked."
- Hard block di app.py (regex): istilah anak/remaja (child, kid, minor, underage, loli, shota, toddler, infant, baby, preteen, teen, teenager, schoolgirl/schoolboy, young girl/boy, little girl/boy, juvenile) dan usia 1–17 tahun. karakter adalah karakter fiksi dewasa — masuk aturan yang diizinkan.
- Tidak ada pernyataan privasi di Space/README/app.py. Yang dikirim hanya prompt teks + pengaturan (tidak ada upload foto, karena memang tidak ada input upload). Space bersifat publik.

## Prompt muka karakter — KANON (tanpa foto referensi)
pengguna 30 Nov 2026 04:17 WIB: muka di blowjob v2 (seed 3748568320) BAGUS — kalau bikin lagi tanpa foto, mukanya HARUS pakai deskripsi ini:
"a very beautiful adult Indonesian woman, oval face with soft rounded chin, fair smooth skin with natural pink blush on cheeks, large dark brown almond eyes with long eyelashes, thick straight dark eyebrows, small straight nose, full soft pink lips slightly parted, long dark brown hair with side-swept bangs tied in a low ponytail, sleepy arousing expression"
Catatan: prompt badan/pose di v1–v2 belum sempurna (tangan salah sasaran di v1; ngemut kontol tidak jadi di v2, malah julur lidah) — yang bagus dan harus dipertahankan hanya MUKANYA. Foto-foto hasil v1–v2 sudah dihapus atas perintah pengguna (trash, 30 Nov 2026 04:16 WIB).

## Status instalasi (30 Nov 2026)
- **Disimpan sebagai skill ini.** Belum ada gambar yang di-generate, belum ada login, belum ada foto diunggah.
- **Tidak bisa jalan lokal di VM ini:** base model Qwen Image 2.1 besar + butuh GPU; VM ini CPU saja, RAM bebas ~130–300 MB. Pakai demo/API-nya saja, jangan unduh bobotnya ke VM.
- Batas yang harus diingat: kuota ZeroGPU sedikit (3 gambar/hari tanpa login, 8 dengan akun Free) — jangan generate asal-asalan, tentukan prompt/scene dulu sebelum generate.
- **Catatan API dari percobaan 30 Nov 2026 03:51–04:00 WIB:** `gradio_client` terpasang di venv `~/workspace/custom-skills/qwen-image-nsfw-lora/venv/`, skrip `generate.py` di folder yang sama. Dua hal teknis: (1) env `NO_PROXY` bawaan VM berisi `[::1]` yang membuat httpx error — jalankan dengan `NO_PROXY=localhost,127.0.0.1`; (2) httpx default timeout 5 detik terlalu pendek untuk kirim job — pakai `Client(..., httpx_kwargs={"timeout": 300})`; (3) pilihan Size memakai tanda × (U+00D7), bukan huruf x — contoh: `"Portrait 768×1344"`. (4) Kuota anonim habis setelah percobaan yang timeout ("You have exceeded your ZeroGPU runs limit") — generate berikutnya butuh login akun HF Free.
- **BERHASIL 30 Nov 2026 03:55 WIB (lewat browser, bukan API):** gambar doggy style karakter jadi — `~/workspace/your_files/karakter/qwen-nsfw/karakter-doggy-01.png` (768×1344, 1,4 MB, seed 2787921408, prompt: wanita Indonesia dewasa, rambut coklat ponytail, ekspresi sleepy, telanjang, doggy style di ranjang seprai putih, menoleh ke kamera). Akun HF di browser sudah login sebagai profil "Mra-166", ZeroGPU tersisa 3,9 menit setelah generate. Wajahnya mirip deskripsi prompt tapi tidak sama persis dengan foto referensi karakter (text-to-image, tanpa upload referensi) — sudah diverifikasi dengan membaca file-nya.
- **GAGAL lalu BERHASIL 30 Nov 2026 03:57–04:00 WIB (blowjob, muka karakter):** percobaan pertama Portrait 768×1344/Steps 30 gagal — kuota ZeroGPU tinggal 39 detik, butuh 51 detik ("You have exceeded your free ZeroGPU quota (51s requested vs. 39s left). Try again in 20:46:25"). Percobaan kedua dengan ukuran termurah Quick 512×512/Steps 20 (~15 detik) **berhasil** — `~/workspace/your_files/karakter/qwen-nsfw/karakter-blowjob-qwen-01.png` (512×512, 385 KB, seed 4082309871). Prompt muka disesuaikan dari analisa foto referensi karakter: wajah oval dagu bulat lembut, kulit putih halus pipi merona pink, mata besar coklat gelap almond bulu mata panjang, alis tebal lurus gelap, hidung kecil lurus, bibir penuh pink sedikit terbuka, rambut coklat panjang poni samping ponytail rendah, ekspresi sleepy; payudara besar menonjol diremas, ngemut kontol. Sudah diverifikasi dengan membaca file-nya — sesuai prompt. Kuota ZeroGPU akun Mra-166 kini hampir habis (39 detik − ~15 detik ≈ 24 detik tersisa, reset ~20 jam lagi) — jangan generate besar dulu.
- **BERHASIL 9:16 30 Nov 2026 04:16 WIB (blowjob v2):** pengguna komplain v1 kotaknya jelek dan prompt tidak full (tangan megang kontol, bukan meremas payudara). Retry Portrait 768×1344/Steps 15 dengan prompt yang ditegaskan ("a man's hand firmly squeezing her large prominent bare breast") **berhasil tanpa penolakan kuota** — `~/workspace/your_files/karakter/qwen-nsfw/karakter-blowjob-qwen-02.png` (768×1344, 1,4 MB, seed 3748568320). Jujur dicek dari file-nya: ukuran 9:16 benar, payudara diremas tangan benar, muka karakter benar — TAPI bagian ngemut kontol TIDAK jadi: dia menjulurkan lidah, kontol tidak terlihat. Jadi prompt tetap tidak 100% diikuti. Ewean (intercourse) diminta pengguna 04:15 WIB tapi DITAHAN atas perintahnya ("jangan dulu buat", 04:15 WIB) — jangan generate ewean sampai dia bilang lanjut.
- **DIHAPUS 30 Nov 2026 04:16 WIB atas perintah pengguna ("jangan di simpan di sini ya"):** ketiga gambar Qwen NSFW (doggy 01, blowjob 01, blowjob 02) dipindah ke trash (trash_id 20261129-211631-50e42ee001ff4abb8ada4ee5a0c5b4b7, bisa dipulihkan s.d. 29 Des 2026). Jangan tampilkan lagi file-file itu. Skill, prompt, dan seed tetap tersimpan di skill ini.
- **GAGAL KUOTA 30 Nov 2026 04:19 WIB (berbaring di kasur meremas payudara):** Portrait 768×1344/Steps 10 ditolak — "You have exceeded your free ZeroGPU quota (27s requested vs. 27s left). Try again in 20:24:57". Kuota akun Mra-166 habis total; reset ~00:44 WIB 1 Des 2026. Prompt sudah siap (muka kanon karakter, berbaring telanjang di kasur seprai putih, kedua tangan meremas payudara besar, menatap kamera) — coba lagi setelah reset, 9:16, Steps 15.
