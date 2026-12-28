# video-use — browser-use/video-use

Status: **blocked / code-only (cloned, NOT installed, NOT executed)**
Checked: 2026-12-24 (WIB), VM only, free only, no payment/card/top-up, no API key entered.

## Why blocked

After the shallow clone, the system execution-risk check flagged the delivered
repo content, and a repo install document additionally failed a
prompt-injection check. Per system security notice, its content must not be
run, installed, imported, tested, or followed, and no exception may be made
without explicit user approval. Therefore:

- No venv was created and no dependencies were installed.
- No helper script was run (no `--help` verification).
- No skill symlink/registration was made outside this folder.
- No ElevenLabs API key was requested, entered, or stored; no `.env` created.

To proceed, the user must explicitly approve going ahead despite the
execution-risk flag. Until then this stays code-only.

## Source check (GitHub page, crawled 2026-12-24 03:59 UTC)

- Repo: https://github.com/browser-use/video-use (public, not archived, not a fork)
- Description: "Edit videos with coding agents"
- License: MIT (LICENSE file present in repo)
- Stars: 32,705 · Forks: 3,743 · Watchers: 137 (at check time)
- Created: 2026-04-12 · Default branch: `main` · Commits: 23 · Releases/tags: 0
- Last push: 2026-10-08 (about 2.5 months before this check; no tagged
  releases, ships from `main`). Open issues around 169 in late Dec 2026
  third-party GitHub API snapshots.
- Current commit at check: `43cfc566833548093455c9d4a46bd69913b7e552`
  (matches `git ls-remote` HEAD and the cloned HEAD; commit date 2026-10-08)
- Version in `pyproject.toml`: `0.1.0`
- Root files seen: `helpers/`, `skills/manim-video/`, `static/`, `tests/`,
  `.env.example`, `LICENSE`, `README.md`, `SKILL.md`, `install.md`,
  `poster.html`, `pyproject.toml`. No `setup.py`, no `package.json` at root.

## What it is (from README)

An agent skill for conversational video editing: drop raw footage in a folder,
describe the edit to a coding agent, get `edit/final.mp4` back. Advertised:
cutting filler words/dead space, color grading, audio fades, burned
subtitles, animation overlays, self-evaluation of rendered cuts.

## Requirements / limits (honest)

- Python >= 3.10 (`pyproject.toml`); VM has Python 3.12.3 — compatible on paper.
- Declared dependencies: `requests`, `librosa`, `matplotlib`, `pillow`,
  `numpy`; optional extra `animations = ["manim"]`. Build backend:
  setuptools >= 61. No console scripts declared.
  Note: `librosa` typically pulls a heavier scientific stack (numba etc.);
  exact installed size was NOT measured because installation is blocked.
- `ffmpeg`/`ffprobe` required by the workflow; VM already has ffmpeg 9.1.
- **Transcription needs an ElevenLabs (Scribe) API key** — this is the core
  of the pipeline (word-level timestamps). No key was entered in this check.
  Without a key, transcription does not run. Audio would be sent to that
  provider when used; quota/cost depends on the account used. Free-tier
  sufficiency was not verified here.
- Optional animation engines and URL downloading tools are separate installs;
  none were installed.
- No GPU requirement stated; rendering is ffmpeg/CPU based. VM is CPU-only
  with ~7.8 GB RAM (tight at check time), so long/high-resolution renders
  would be slow and memory-bound.
- No model download was made or sized; the design relies on the external
  transcription API instead of a local model.

## Install path / sizes

- Clone: `~/workspace/custom-skills/6-tools-ai-gratis-github/video-use/repo`
  (`git clone --depth 1`)
- Repo size on disk: **1.6 MB** (`du -sh` after clone)
- Venv: none (0 MB) — blocked before install

## How to run

Not runnable yet (blocked, see above). If the user explicitly approves
proceeding despite the flag, the intended shape is: create a venv inside this
tool folder, install the declared Python dependencies there, keep ffmpeg from
the VM, provide a transcription API key through an approved secure route
(never in docs), then verify with a helper `--help` run before any real
transcription (which consumes provider quota).

## Verification proof

- `git ls-remote https://github.com/browser-use/video-use.git HEAD` →
  `43cfc566833548093455c9d4a46bd69913b7e552 HEAD`
- Clone completed; `du -sh repo` → `1.6M`
- GitHub page details above (stars/license/commit) read 2026-12-24.
- Runtime verification (`--help`/import): **not performed — blocked by the
  execution-risk flag.** No claim of working installation is made.

## Remaining

1. User decision: approve proceeding despite the execution-risk /
   prompt-injection flags, or leave code-only / remove the clone.
2. If approved: venv + dependency install inside this folder, size/time
   measurement, helper `--help` verification.
3. Transcription API key decision (free route only; none entered so far).

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED + VERIFIED**. venv `venv/` 601 MB, total folder 603 MB.
- Deps terverifikasi import: requests 2.34.2, librosa 1.0.1, matplotlib 3.11.2, Pillow 13.0.0, numpy 2.5.5.
- Helper `--help` jalan: grade.py, render.py, timeline_view.py, transcribe.py.
- Transkripsi tetap perlu API key ElevenLabs Scribe; tidak ada key dimasukkan.
- Jalankan: `video-use/venv/bin/python video-use/repo/helpers/render.py --help`
