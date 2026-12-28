# SKILL: figma-context-mcp (Framelink MCP for Figma)

> Catatan status: repo ini sudah ter-clone di folder ini (clone `--depth 1`, `.git` sudah
> dihapus), TAPI instalasi/build/test **belum dilakukan** karena konten repo gagal dalam
> pemeriksaan risiko eksekusi sistem — pemrosesan lanjutan (install/build/test) butuh
> persetujuan eksplisit dari pengguna. File ini hanya dokumentasi hasil baca README
> dan `package.json`, tanpa menjalankan kode apa pun dari repo.

## Apa fungsinya

Server MCP (Model Context Protocol) bernama `figma-developer-mcp` yang memberi coding
agent (mis. Cursor dan AI client lain yang mendukung MCP) akses ke data Figma.
Agent bisa mengambil metadata file/frame/group Figma, lalu mengimplementasikan
desain itu menjadi kode di framework apa pun — diklaim jauh lebih akurat dibanding
menempel screenshot. Server ini menyederhanakan respons Figma API supaya hanya
info layout dan styling yang paling relevan yang sampai ke model.

- Repo sumber: https://github.com/GLips/Figma-Context-MCP
- Paket npm: `figma-developer-mcp`
- Versi yang ter-clone (dari `package.json`): **0.13.2**
- Lisensi: MIT. Bahasa: TypeScript (Node >= 20.20.0). Package manager: pnpm.
- Ukuran folder saat clone: 872K (belum ada `node_modules`).

## Kapan dipakai

- pengguna punya desain di Figma dan mau diubah jadi kode (dashboard, landing page,
  komponen UI) lewat agent, tanpa menempel screenshot manual.
- Dipakai bersama skill OpenDesign / Motionite: Figma jadi sumber desain, OpenDesign
  atau Motionite jadi eksekusi visual/video-nya.
- Alur tipikal: buka chat agent di IDE → tempel link file/frame/group Figma →
  minta agent mengimplementasikan desain tersebut.

## Cara pakai minimal

Perintah dan konfigurasi persisnya ada di `README.md` di folder ini (bagian
"Getting Started") — sengaja tidak disalin ke sini karena pemeriksaan risiko
eksekusi. Garis besarnya:

1. Server MCP ini didaftarkan di file konfigurasi MCP milik editor/AI client
   (bagian `mcpServers`), dijalankan lewat `npx` dengan paket
   `figma-developer-mcp`.
2. Server butuh **Figma Personal Access Token** (dibuat di pengaturan Figma,
   lihat tautan bantuan Figma di README). Token bisa diberikan sebagai argumen
   server atau variabel environment.
3. Setelah terdaftar, cukup tempel link Figma di chat agent dan minta
   implementasi desainnya.

## Catatan pribadi buat pengguna

- **BLOKIR — Token Figma:** pemakaian nyata server ini WAJIB token Figma.
  Sesuai arahan tugas, token TIDAK dicoba dibuat/diminta/di-login-kan. Ini
  blocker yang hanya bisa dibuka pengguna sendiri (buat Personal Access Token
  di Figma, lalu isi ke konfigurasi MCP).
- **Belum terverifikasi di VM ini:** `pnpm install`, `pnpm build`, dan
  `pnpm test` (vitest) belum dijalankan karena pemeriksaan risiko eksekusi.
  Skrip yang tersedia menurut `package.json`: `build`, `type-check`, `test`,
  `start`, `lint`, `format`.
- Cocok untuk workflow konten/desain pengguna: desain Figma → kode via agent →
  dipoles di OpenDesign / dianimasikan di Motionite. Tapi ingat preferensi
  pengguna soal brand: jangan biarkan agent menggambar ulang logo/wordmark —
  pakai aset logo resmi seperti biasa.
- Server ini juga punya mode HTTP dan CLI (`start:http`, `start:cli`) selain
  mode stdio default untuk MCP.
