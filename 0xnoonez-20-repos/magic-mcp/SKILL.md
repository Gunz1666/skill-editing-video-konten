# Magic MCP (21st MCP) — SKILL

> **Sumber:** https://github.com/21st-dev/magic-mcp (21st.dev)
> **Versi terverifikasi:** paket `@21st-dev/magic` **0.2.3** (dari `package.json`, 21 Nov 2026)
> **Dipakai untuk:** mencari dan mengambil komponen UI dari katalog 21st.dev langsung di dalam coding agent (Claude Code, Cursor, Codex, dsb.) — "seperti v0, di dalam Claude Code".

## Apa ini — PENTING: namanya sudah berubah

**Magic MCP sekarang adalah 21st MCP.** Paket `@21st-dev/magic` masih diterbitkan, tapi sejak v0.2.0 ia hanya proxy tipis yang meneruskan pesan MCP ke server 21st MCP yang terpadu. Semua kunci API Magic yang lama **sudah di-reset dan tidak berlaku** — harus membuat kunci baru di https://21st.dev/mcp.

Yang dilakukan server ini: pencarian katalog komponen/tema/template, pengambilan kode komponen (berbayar untuk sebagian), bookmark, library tim, dan pembuatan UI dengan varian. Tool yang tersedia antara lain `search`, `get_component`, `generate`, `get_inspiration`, `search_logo`. Nama tool lama Magic masih diterima dan diterjemahkan ke nama baru.

## Kapan dipakai

- Saat membangun UI dan mau memakai komponen yang sudah jadi dari 21st.dev tanpa keluar dari agent.
- Saat butuh inspirasi komponen atau varian UI yang digenerate (butuh akses AI di akun 21st — cek `get_usage.aiGenerationEnabled`).

## Cara pakai (minimal)

Cara yang dianjurkan — instal lewat 21st CLI:

```bash
npx @21st-dev/cli@latest init --client cursor   # atau: claude | vscode | windsurf | codex
```

Atau manual sebagai MCP server HTTP (tambahkan ke konfigurasi MCP client-mu):

```json
{
  "mcpServers": {
    "21st": {
      "url": "https://21st.dev/api/mcp",
      "headers": { "x-api-key": "API_KEY_21ST_KAMU" }
    }
  }
}
```

Bisa juga sebagai plugin agent:

```bash
# Claude Code
claude plugin marketplace add 21st-dev/magic-mcp   # lalu: /plugin install 21st
# Codex CLI
codex plugin marketplace add 21st-dev/magic-mcp
```

Kunci API diatur di variabel `API_KEY_21ST`. Kunci gratis didapat di https://21st.dev/mcp.

## Blocker — baca dulu

- **Butuh API key 21st.dev** untuk pemakaian nyata. Tanpa key, server tidak bisa dipakai. Key lama Magic tidak berlaku lagi.
- **Akses AI (generate) terpisah** — daftar komponen (`search`, `get_component`) bisa dipakai tanpa AI; pembuatan UI (`generate`) hanya muncul kalau akses AI diaktifkan di akun. Kalau mendapat `ai_subscription_required`, jangan retry sebelum AI diaktifkan.
- Status: **DOKUMENTASI SAJA** — tidak ada instalasi/test yang dijalankan di VM (butuh API key milik pengguna).

## Catatan buat pengguna

- Ini pelengkap shadcn/ui + Magic UI: ketiganya satu keluarga (21st.dev adalah rumah bagi Magic UI dan Magic MCP). Alur ideal: cari komponen lewat MCP ini → pasang ke proyek → kustomisasi.
- Kalau suatu hari pengguna membuat akun 21st.dev, kunci gratisnya cukup untuk pencarian dan pengambilan komponen; pembuatan UI oleh AI mungkin butuh langganan — cek halaman harga saat itu.
