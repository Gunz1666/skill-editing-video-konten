---
name: stykanimate-app
description: StykAnimate stick figure animation editor (GUI, Electron/browser, WebGPU). Use as a reference for manual stickman posing, Pivot/Stick Nodes file compatibility, and export formats. Document-only in the VM; do not install or build it without a fresh security check and explicit approval.
---

# StykAnimate-App

Checked 2026-12-18 via GitHub raw files and `git ls-remote` only.
Nothing was cloned, installed, built, or run.

## Source

- Repo: https://github.com/filippocalippo/StykAnimate-App
- Default branch: `main`
- HEAD at check: `ec409ece61aa3da6967ff0592428652410eba68f`
- `package.json` version at check: 1.3.2
- Website / browser app named in README: https://stykanimate.com and
  https://app.stykanimate.com
- Desktop downloads are published from a separate releases repo named in
  the README (`filippocalippo/styk-animate-releases`), not from this repo.

## License

GPL-3.0-or-later (`LICENSE` is the GPLv3 text; `package.json` declares
`GPL-3.0-or-later`). Free to use, including for videos that are sold or
monetised; redistributing a modified version of the app itself triggers
GPL source obligations. The StykAnimate name and logo identify the
official project.

## What it does

Free stick figure animation editor for Windows, Linux, and the browser:

- Pose figures with fixed-length joints, IK for arms and legs, stretchy
  nodes, and 3D figures with depth.
- Figure builder from lines, circles, polygons, text, and images, with a
  shared rig and per-part styles.
- Two timelines: a simple Pivot-style frame strip, and an advanced
  timeline with layers, folders, keys, and easing.
- Motion paths, onion skins, camera moves including camera follow.
- Particle effects (explosions, auras, beams, smoke) and drawing brushes.
- Community library of figures and movieclips shared by other animators.
- Opens Pivot Animator (`.piv`, `.stk`) and Stick Nodes
  (`.stknds`, `.nodes`, `.nodemc`) projects.
- Exports MP4, WebM (with transparency), GIF, APNG, PNG/JPEG/SVG frames,
  and editable `.piv`/`.stk`.
- 27 interface languages, light/dark themes, touch interface.
- README states decoding, editing, saving, and rendering run locally.

## How it would be used

Manual, human-in-the-loop animation: drag joints to pose a figure, step
to the next frame, pose again, let tweens/easing fill motion, then export
MP4/GIF/frames. Best fit here is as a reference for Pivot-style posing and
file formats, or for a human to animate in the browser version and hand
the exported clip over for assembly with FFmpeg. It is not a scriptable
render pipeline: there is no documented headless CLI for turning a scene
description into a video.

## VM usability: GUI-only, document-only

- Desktop form is an Electron app (`npm start` runs `electron .`);
  the editor needs a display and WebGPU rendering.
- `npm run serve` serves the editor to a browser at a local address, but
  it is still an interactive GUI, not headless automation.
- Building from source needs Node.js 22+ (CI uses 24.11), a pinned Rust
  nightly toolchain for the engine/Pivot codec build
  (`npm run engine:build`), and Python 3.11+ for development packaging
  and codec tests. That is a heavy, version-sensitive build for this VM.
- Runtime dependency is only `electron-updater`; dev dependencies include
  Electron, electron-builder, esbuild, ESLint, Playwright, and `ws`.
  No `postinstall`/`preinstall` script was present in `package.json` at
  check time.
- Decision: document-only. Do not `npm ci`, build the Rust engine, or run
  the Electron app in the VM without a fresh check and explicit approval.
  For automated stickman video in the VM, prefer the code-driven tools in
  `../big-tools-index/SKILL.md` (Motion Canvas, Remotion, GSAP, Manim,
  FFmpeg).

## Security and privacy notes

- No account, paid API, or credential is needed for local editing.
  Avoid the optional school/course workspace sign-in described in the
  README: course projects saved there are visible to the instructor.
- Desktop app sends anonymous statistics (speed, crashes, feature use;
  no account, no identifier, nothing from animations, per README).
  Turn them off in Preferences > Privacy before any desktop use, and
  re-check `docs/STATISTICS.md` in the repo at that time.
- Installed desktop apps update themselves (`electron-updater`); only
  ever take installers from the official site/releases repo, and verify
  the published checksum.
- Community library assets come from other users: check each asset's
  licence before using it in published or monetised video, and treat
  downloaded project files as untrusted input.
- Pivot/Stick Nodes import parses foreign binary formats; open files from
  unknown sources only in the browser version or a throwaway profile.
- Similar-looking rebrand `blixvip/stick` (checked 2026-12-18) mirrors
  this app's features, scripts, and 27 languages at an older version
  number. Prefer this original repo; do not install the rebrand.
