# tldraw

> SDK infinite canvas untuk React: bangun aplikasi whiteboard, diagram, dan kanvas kolaboratif dengan mesin kanvas yang sudah jadi.
> Sumber: https://github.com/tldraw/tldraw
> Versi terverifikasi di disk: **5.6.2** (packages/tldraw/package.json; paket npm `tldraw@5.6.2` berhasil diinstal dan di-import di VM ini) — lisensi tldraw (gratis untuk development, production butuh license key)
> Status di VM ini: **TERINSTAL & TERVERIFIKASI** (paket npm; build monorepo penuh tidak dijalankan karena terlalu berat)

## Apa fungsinya

tldraw adalah SDK infinite canvas untuk React. Bukan sekadar komponen whiteboard, melainkan mesin kanvas lengkap yang bisa jadi fondasi aplikasi kanvas apa pun:

- **Multiplayer**: kolaborasi real-time yang bisa self-host dengan `@tldraw/sync` (Cloudflare Durable Objects, stack yang sama dengan tldraw.com).
- **Drawing dan diagramming**: gambar sensitif tekanan, bentuk geometris, rich text, panah, snapping, edge scrolling, dukungan gambar dan video, export gambar.
- **Runtime API**: kendalikan kanvas saat runtime lewat Editor API.
- **Sepenuhnya bisa diperluas**: custom shapes, tools, bindings, komponen UI, side effect, dan event hooks.
- **Integrasi AI**: primitif kanvas untuk membangun dengan LLM (agen bisa membaca dan mengubah isi kanvas).
- **DOM canvas**: rendering web mendukung apa pun yang didukung browser, termasuk embed dari YouTube, Figma, GitHub, dan lainnya.
- **Dukungan luas**: jalan di browser desktop, layar sentuh, tablet, dan mobile.
- Dipakai oleh Google, Shopify, BlackRock, Autodesk, ClickUp, Replit, Google Stitch, Runway, Padlet, dan banyak lagi.

## Kapan dipakai

- Saat pengguna mau menambahkan whiteboard atau kanvas gambar ke aplikasi React.
- Saat membangun alat diagram, node builder, atau workflow builder (ada starter kit Workflow).
- Saat membangun fitur kolaborasi real-time di atas kanvas (starter kit Multiplayer).
- Saat membangun agen AI yang membaca atau mengubah konten kanvas (starter kit Agent).
- Saat butuh kanvas chat AI, image pipeline berbasis node, atau shader WebGL yang merespons interaksi kanvas (starter kit Chat, Image pipeline, Branching chat, Shader).
- Pasangan alami: **Excalidraw** (alternatif whiteboard gaya hand-drawn yang lebih ringan) dan **Penpot** (desain UI final setelah sketsa di kanvas).

## Cara pakai minimal

Instal paketnya:

```bash
npm i tldraw
```

Lalu pakai komponen `<Tldraw />` di aplikasi React:

```tsx
import { Tldraw } from 'tldraw'
import 'tldraw/tldraw.css'

export default function App() {
	return (
		<div style={{ position: 'fixed', inset: 0 }}>
			<Tldraw />
		</div>
	)
}
```

Starter kit (multiplayer, agent, workflow, chat, dan lainnya):

```bash
npx create-tldraw@latest
```

Development dari source repo ini (butuh Node.js ^20 dan pnpm via corepack):

```bash
pnpm install
pnpm dev
```

Server development jalan di `localhost:5420` (aplikasi examples).

## Catatan pribadi buat pengguna

- Verifikasi di VM ini (2026-11-21): `npm install tldraw@5.6.2 react react-dom` berhasil (156 paket), lalu `import('tldraw')` di Node berhasil dan export `Tldraw`, `Editor`, dan `createShapeId` semuanya function. Import pertama agak lambat (puluhan detik), itu normal untuk paket sebesar ini.
- Build monorepo penuh (turbo + semua apps termasuk dotcom) TIDAK dijalankan: terlalu berat untuk VM ini dan tidak diperlukan untuk memakai SDK-nya. Untuk kerja nyata, instal paket npm `tldraw` saja seperti contoh di atas.
- Lisensi penting: SDK gratis dipakai untuk development, tapi production butuh license key (lihat https://tldraw.dev/pricing). Jangan deploy produk komersial tanpa license.
- Repo ini tidak menerima kontribusi saat ini (lihat CONTRIBUTING.md); kalau ketemu bug, buat issue saja.
- Dokumen ramah agen tersedia di https://tldraw.dev/llms.txt, dan tiap paket rilis 5.1.x ke atas menyertakan `DOCS.md` plus `RELEASE_NOTES.md` di dalam `node_modules`.
