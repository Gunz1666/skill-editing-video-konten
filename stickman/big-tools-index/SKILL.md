---
name: stickman-big-tools-index
description: Index of big animation tools for stickman video work, checked against what is already in the VM. Use before installing any animation tool, to reuse the existing Motion Canvas, Remotion, GSAP, Anime.js, Manim, or FFmpeg setup, and to see why Pencil2D, OpenToonz, and Synfig are document-only.
---

# Stickman Big Tools Index

Checked 2026-12-18 against the VM. Rule: do not reinstall big tools that are
already here. GUI animation suites are document-only in this index; none of
them was installed for this check.

Runtime already present: Node v24.22.1, npm 10.9.4, Python 3.12.3.

## Summary

| Repo | Status | Local path / version | License | Stickman use |
| --- | --- | --- | --- | --- |
| motion-canvas/motion-canvas | Already have | `~/workspace/custom-skills/okapi-fukugyo-14-repos/motion-canvas` clone 3.17.2; `~/workspace/custom-skills/okapi-fukugyo-14-repos/mc-verify/node_modules/@motion-canvas/core` 3.17.2 | MIT | Code-driven 2D vector scenes, generator timeline |
| remotion-dev/remotion | Already have | `~/workspace/custom-skills/nanajiang-20-repos/test-remotion/node_modules/remotion` 4.0.539; `~/workspace/custom-skills/motionite/examples` pins remotion 4.0.539; docs in `nanajiang-20-repos/14-remotion` and `03-remotion-skills` | Custom Remotion License, not MIT (see below) | React stickman components, deterministic MP4 render |
| greensock/GSAP | Already have (clone) | `~/workspace/custom-skills/nanajiang-20-repos/13-gsap` clone 3.15.1, `dist/` and `esm/` present | GSAP standard "no charge" license, not MIT | SVG limb timelines, easing, MotionPath, MorphSVG |
| juliangarnier/anime | Already have | `~/workspace/custom-skills/okapi-fukugyo-14-repos/anime.js` clone 4.5.0; `animejs-test/node_modules/animejs` 4.5.0 | MIT | Lightweight SVG/DOM tweening, stagger, springs |
| ManimCommunity/manim | Already have | `~/workspace/custom-skills/nanajiang-20-repos/15-manim/venv/bin/manim`, Manim Community v0.22.1 | MIT | Precise explainer scenes, transforms, diagrams |
| pencil2d/pencil | Document-only, not installed | No binary, no dpkg package found | GPL-2.0-only | Hand-drawn frame-by-frame stickman |
| opentoonz/opentoonz | Document-only, not installed | No binary, no dpkg package found | Modified BSD (BSD-3-Clause) | Studio xsheet, levels, camera, effects |
| synfig/synfig | Document-only, not installed | No binary, no dpkg package found | GPL-3.0 at repo root; some components GPL-2.0-or-later | Vector tweening, cut-out rigs, bones |
| FFmpeg/FFmpeg | Already have | `/usr/bin/ffmpeg` and `/usr/bin/ffprobe`, version 8.1.2; skills `nanajiang-20-repos/20-ffmpeg` and `~/workspace/custom-skills/ffmpeg-skill` | LGPL-2.1+ / GPL depending on build; this build has `--enable-gpl`, treat the binary as GPL | Final assembly: frames to MP4, audio, captions, resize |

## Already have: details

### Motion Canvas 3.17.2

- Clone: `~/workspace/custom-skills/okapi-fukugyo-14-repos/motion-canvas`
  (monorepo, do not build the whole monorepo).
- Installed packages verified in
  `~/workspace/custom-skills/okapi-fukugyo-14-repos/mc-verify`:
  `@motion-canvas/core`, `@motion-canvas/2d`, `@motion-canvas/ui` at 3.17.2.
- License: MIT (LICENSE file in the clone).
- Stickman use: write the figure and its moves as TypeScript generator
  functions, preview in the Vite editor, sync motion to narration timing.
  Good when a scene is a sequence of timed actions rather than a template.

### Remotion 4.0.539

- Installed: `~/workspace/custom-skills/nanajiang-20-repos/test-remotion`
  (`remotion` and `@remotion/cli` 4.0.539 in `node_modules`).
- Main working skill: `~/workspace/custom-skills/motionite`
  (its `examples/package.json` pins `remotion`, `@remotion/cli`, and
  `@remotion/renderer` at 4.0.539, React 19.3.1).
- Docs only: `~/workspace/custom-skills/nanajiang-20-repos/14-remotion`
  (pointer) and `03-remotion-skills` (official agent skills, 4.0.545).
- License correction: Remotion is not MIT. The upstream LICENSE stored in
  `14-remotion/LICENSE-upstream.md` is a custom two-tier license: free,
  including commercial video creation, for individuals, non-profits, and
  for-profit organisations with up to 3 employees; larger for-profit
  organisations need a paid Company License. Selling a derivative of
  Remotion itself is not allowed.
- Stickman use: best default for repeatable stickman shorts. The figure is a
  React component, poses are props, every frame is deterministic, captions
  and batch variants come from data.

### GSAP 3.15.1

- Clone: `~/workspace/custom-skills/nanajiang-20-repos/13-gsap`
  (package version 3.15.1, `dist/` and `esm/` builds present; the skill note
  says install verification was deferred, so import from the clone or add
  `gsap` to a project before relying on it).
- License: GSAP standard "no charge" license, not MIT. Free including all
  formerly paid plugins and commercial use; read the standard license before
  redistributing the library itself.
- Stickman use: the strongest timeline/easing tool here for SVG stick
  figures: limb rotation sequences, MotionPath walks, MorphSVG pose changes.
  It animates in a browser, so pair it with Remotion, Motion Canvas, or a
  frame capture plus FFmpeg to get a video file.

### Anime.js 4.5.0

- Clone: `~/workspace/custom-skills/okapi-fukugyo-14-repos/anime.js` 4.5.0.
- Installed: `~/workspace/custom-skills/okapi-fukugyo-14-repos/animejs-test/node_modules/animejs` 4.5.0.
- License: MIT.
- Stickman use: lightweight alternative to GSAP for simple SVG/DOM moves,
  stagger, spring easing, and line-drawing effects. Note the v4 API differs
  from v3 examples found online. Same browser-capture caveat as GSAP.

### Manim Community v0.22.1

- Installed in its own venv:
  `~/workspace/custom-skills/nanajiang-20-repos/15-manim/venv/bin/manim`
  reports Manim Community v0.22.1. Not on the global PATH; call the venv
  binary directly. Skill and example scene are in the same folder.
- License: MIT.
- Stickman use: headless CLI render of precise explainer scenes. Best when
  the stickman points at diagrams, formulas, or transforms; overkill for
  character acting.

### FFmpeg 8.1.2

- Binaries: `/usr/bin/ffmpeg`, `/usr/bin/ffprobe`, version 8.1.2, with
  libx264, libx265, libvpx, libass, and drawtext in the build.
- Skills: `~/workspace/custom-skills/nanajiang-20-repos/20-ffmpeg` and
  `~/workspace/custom-skills/ffmpeg-skill`.
- License: FFmpeg is LGPL-2.1+ by default and GPL when built with
  `--enable-gpl`; this build shows `--enable-gpl` in its configuration, so
  treat this binary as GPL. Using it to render videos does not put the
  videos under GPL.
- Stickman use: the finisher for every pipeline above: PNG sequence to MP4,
  audio mux and loudness, burned captions, 9:16 resize/crop, GIF export,
  ffprobe QA.

## Document-only: GUI suites (not installed)

None of these three is in the VM (no binary on PATH, no dpkg package). They
are recorded here so a future decision is informed; installing any of them
is a separate, explicit decision.

### Pencil2D (pencil2d/pencil)

- License: GPL-2.0-only.
- What it is: simple hand-drawn, frame-by-frame 2D animation (bitmap and
  vector layers, onion skin), projects in `.pclx`, export to image sequence,
  GIF, MP4/WebM.
- Headless: it ships a command-line exporter that renders a saved project to
  a movie or image sequence without manual GUI steps, but it is still the Qt
  GUI binary, so expect to need an offscreen Qt platform on a server. Exact
  flags vary by version; check `pencil2d --help` on the installed version
  before scripting it.
- Stickman fit: fastest if a human draws the poses by hand. Weak for
  automation because every pose is a drawing, not code.

### OpenToonz (opentoonz/opentoonz)

- License: Modified BSD (BSD-3-Clause) for the core; third-party parts keep
  their own licenses.
- What it is: full studio 2D suite (xsheet timing, levels, camera, effects,
  cleanup/vectorize), scenes in `.tnz`.
- Headless: yes, the strongest of the three. `tcomposer` renders a `.tnz`
  scene to a frame sequence from the command line, and the built-in
  scripting engine can run without a window; use `QT_QPA_PLATFORM=offscreen`
  on a display-less machine, then assemble frames with FFmpeg.
- Stickman fit: professional pipeline, but heavy to install and learn.
  Only worth it if hand-drawn levels plus camera/effects work becomes the
  main production style.

### Synfig (synfig/synfig)

- License: GPL-3.0 at the repository root; some components are
  GPL-2.0-or-later. Check the component before redistributing code.
- What it is: vector 2D animation built on tweening: set keyframes and the
  in-betweens are interpolated. Cut-out rigs and bones suit a reusable
  stick figure. Projects in `.sif` / `.sifz`.
- Headless: yes. The GUI is Synfig Studio; the separate `synfig` command
  renders a project without the GUI, for example to a PNG sequence, GIF, or
  an FFmpeg video target. This split makes it the most scriptable GUI option
  of the three.
- Stickman fit: best GUI candidate if a rigged, tweened stickman is wanted
  without writing code, because renders can be automated afterwards.

## Recommended pipeline

1. Default: Remotion (figure as component, deterministic frames, captions)
   or Motion Canvas (timed action scenes), finished with FFmpeg.
2. Motion prototyping in the browser: GSAP first, Anime.js for simple moves.
3. Explainer/diagram scenes: Manim.
4. Hand-drawn or rigged GUI work: Synfig first (headless render), Pencil2D
   for pure hand drawing, OpenToonz only for a full studio pipeline.
   None of the three needs installing until that style is actually chosen.
