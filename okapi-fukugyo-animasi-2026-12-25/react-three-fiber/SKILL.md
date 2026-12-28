# react-three-fiber — Skill (catatan lokal Bahasa Indonesia)

> Repo asli: https://github.com/pmndrs/react-three-fiber — lisensi MIT.
> Penulis: Poimandres (pmndrs). Versi terinstall di VM: @react-three/fiber 9.8.2
> (bersama react, react-dom, three). Terinstall dan terverifikasi render
> kubus 3D: 25 Desember 2026.

## Apa itu React Three Fiber

Renderer React untuk Three.js: scene 3D ditulis sebagai komponen React
deklaratif, bukan kode imperatif. Mesh, lampu, kamera, dan material jadi
elemen JSX (`<mesh>`, `<boxGeometry>`, `<meshStandardMaterial>`), state dan
event React bekerja seperti biasa, dan performanya setara Three.js mentah.

Cocok untuk: website 3D interaktif, visual produk, scene 3D di landing
page, dan bahan render frame untuk video (screenshot per frame).

Ekosistem pmndrs yang sering dipakai bareng: drei (helper siap pakai),
react-three-rapier (fisika, sudah terinstall terpisah), postprocessing
(efek, sudah terinstall terpisah), zustand (state).

## Cara pakai di VM

Lokasi install: `~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/react-three-fiber/`

```jsx
import { Canvas } from '@react-three/fiber'

function App() {
  return (
    <Canvas camera={{ position: [0, 0, 5] }}>
      <ambientLight intensity={0.6} />
      <pointLight position={[5, 5, 5]} />
      <mesh rotation={[0.6, 0.8, 0]}>
        <boxGeometry args={[2, 2, 2]} />
        <meshStandardMaterial color="#2E9BFF" />
      </mesh>
    </Canvas>
  )
}
```

Render/verifikasi tanpa display di VM (sudah terverifikasi):

```bash
cd ~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/react-three-fiber
./node_modules/.bin/esbuild test-scene.jsx --bundle --outfile=test-bundle.js \
  --format=iife --loader:.jsx=jsx
node shot.mjs   # playwright-core + chrome-headless-shell, hasil test-render.png
```

## Catatan VM

- WebGL jalan lewat SwiftShader (`--use-angle=swiftshader`) di
  chrome-headless-shell Playwright; cukup untuk verifikasi dan render
  frame sederhana, lambat untuk scene berat.
- Verifikasi 25 Des 2026: kubus biru ter-render di latar gelap,
  `test-render.png` 400x300.
- Untuk video: render frame per langkah waktu lalu gabung pakai FFmpeg,
  atau pakai Remotion yang sudah terinstall.
