# rive — Skill (catatan lokal Bahasa Indonesia)

> Repo asli: https://github.com/rive-app/rive-wasm — lisensi MIT.
> Penulis: Rive (resmi). Versi terinstall di VM: @rive-app/canvas 2.61.0.
> Terinstall dan terverifikasi animasi jalan: 25 Desember 2026.

## Apa itu Rive

Mesin animasi 2D interaktif: grafis yang bereaksi saat disentuh, di-hover,
atau diberi input (state machine). File animasi `.riv` dibuat di editor
Rive (rive.app), lalu dimainkan di web/app memakai runtime resmi ini
(JavaScript + WebAssembly). Ringan, vektor, tajam di ukuran apa pun.

Cocok untuk: ikon/logo animasi interaktif, tombol dan UI yang hidup,
karakter animasi di website, onboarding, game 2D ringan.

Catatan: membuat file `.riv` sendiri butuh akun Rive gratis di editor
web-nya; runtime untuk memainkannya gratis dan open-source (MIT).

## Cara pakai di VM

Lokasi install: `~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/rive/`

```html
<canvas id="c" width="500" height="500"></canvas>
<script src="node_modules/@rive-app/canvas/rive.js"></script>
<script>
  // WAJIB di VM: arahkan WASM ke file lokal, CDN tidak terjangkau browser
  rive.RuntimeLoader.setWasmUrl('node_modules/@rive-app/canvas/rive.wasm')
  rive.RuntimeLoader.setWasmFallbackUrl('node_modules/@rive-app/canvas/rive_fallback.wasm')
  const r = new rive.Rive({
    src: 'vehicles.riv',
    canvas: document.getElementById('c'),
    autoplay: true,
    onLoad: () => { /* siap */ }
  })
</script>
```

Sajikan lewat HTTP lokal (file:// memblokir fetch WASM/.riv):

```bash
cd ~/workspace/custom-skills/okapi-fukugyo-animasi-2026-12-25/rive
python3 -m http.server 8931
node shot.mjs   # verifikasi headless, hasil test-render.png
```

## Catatan VM

- Tanpa `setWasmUrl` lokal, runtime mengambil WASM dari unpkg/jsdelivr
  dan gagal di browser VM (ERR_TUNNEL_CONNECTION_FAILED).
- Verifikasi 25 Des 2026: contoh resmi `vehicles.riv` ter-load dan
  ter-render (van animasi di latar merah muda), `test-render.png` 500x500.
- Paket lain: `@rive-app/webgl2` untuk renderer WebGL2,
  `@rive-app/react-canvas` untuk React.
