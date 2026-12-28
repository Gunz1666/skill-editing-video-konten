# Penpot

> Platform desain open source untuk tim yang membangun produk digital skala besar. Alternatif Figma yang bisa self-host, berbasis standar terbuka (SVG, CSS, HTML, JSON).
> Sumber: https://github.com/penpot/penpot
> Versi terverifikasi di disk: **2.21.0** (entri teratas CHANGES.md; package.json root masih 2.17.0) — lisensi MPL-2.0, oleh Penpot (Kaleidos)
> Status di VM ini: **DOKUMENTASI SAJA** (tidak di-build, sesuai instruksi: monorepo raksasa)

## Apa fungsinya

Penpot adalah platform desain dan prototyping open source, satu-satunya yang deployment-agnostic: bisa dipakai lewat SaaS di design.penpot.app atau di-deploy sendiri (Docker, Kubernetes, Elestio). Kekuatan utamanya:

- **Self-hosting penuh**: kendali atas infrastruktur desain sendiri, tanpa vendor lock-in, cocok untuk kebutuhan compliance dan governance yang ketat.
- **Standar terbuka**: desain diekspresikan sebagai SVG, CSS, HTML, dan JSON, jadi mudah dibaca developer dan AI.
- **Kolaborasi real-time**: beberapa orang bisa mengedit file yang sama secara bersamaan.
- **Design Tokens native**: single source of truth antara desain dan development, lengkap dengan Components dan Variants untuk design system.
- **Flex Layout dan CSS Grid**: layout responsif yang berperilaku seperti kode asli.
- **Inspect mode**: akses instan ke kode SVG, CSS, dan HTML dari elemen desain.
- **Plugin system dan API terbuka**: workspace bisa diprogram, ada webhook dan access token untuk integrasi ke toolchain development.
- **MCP server resmi** (folder `mcp/`): memungkinkan LLM membaca, mengubah, dan membuat elemen desain lewat Model Context Protocol, alur design-to-design, code-to-design, dan design-to-code.

## Kapan dipakai

- Saat pengguna butuh alat desain UI seperti Figma tapi open source dan bisa di-host sendiri.
- Saat membangun design system yang harus sinkron antara desainer dan developer lewat design tokens.
- Saat butuh alur AI ke desain: MCP server Penpot membiarkan LLM bekerja langsung di file desain.
- Saat butuh export desain ke kode (SVG/CSS/HTML) tanpa alat pihak ketiga.
- Pasangan alami: **Leonardo** (palet warna berbasis kontras untuk design token), **Excalidraw/tldraw** (sketsa cepat sebelum masuk ke desain final di Penpot).

## Cara pakai minimal

### Pakai langsung (tanpa instal)

Buka https://design.penpot.app dan buat akun, atau kunjungi https://penpot.app/self-host untuk opsi deploy.

### Self-host dengan Docker

Penpot menyediakan compose file di folder `docker/`. Ikuti panduan resmi di https://help.penpot.app/technical-guide/getting-started/ (Docker, Kubernetes, atau Elestio). Jangan menebak perintah compose dari ingatan: struktur folder `docker/` di repo ini berisi `devenv/` dan file compose terpisah (`docker-compose.main.yml`, `docker-compose.infra.yml`), jadi ikuti panduan resmi yang sesuai versi.

### MCP server (untuk AI agent)

Cara termudah, jalankan versi rilis yang cocok dengan versi Penpot yang dipakai:

```bash
npx -y @penpot/mcp@latest
```

Lalu jalankan plugin server, buka plugin Penpot MCP di Penpot, dan hubungkan ke MCP server. Detail lengkap: https://help.penpot.app/mcp/ dan `mcp/README.md` di repo ini.

Dari source (butuh Node.js 20+, pnpm):

```bash
cd penpot/mcp
./scripts/setup
pnpm run bootstrap
```

## Catatan pribadi buat pengguna

- Repo ini monorepo besar (Clojure backend, frontend ClojureScript, render WASM, exporter). Sengaja TIDAK di-build di VM ini: build penuh butuh Docker dan waktu lama, dan tidak diperlukan untuk memakai Penpot (pakai SaaS atau Docker image resmi saja).
- Versi di disk adalah snapshot `main` terbaru saat clone (2026-11-21), dengan changelog sampai 2.21.0.
- Kalau suatu saat mau self-host di VPS, mulai dari panduan resmi di atas, bukan dari source repo ini.
- Lisensi MPL-2.0: bebas dipakai dan dimodifikasi, dengan kewajiban membagikan perubahan pada file yang dilisensikan MPL bila didistribusikan.
