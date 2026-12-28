# AutoClip — zhouxiaoka/autoclip

Status: **blocked / code-only (clone incomplete, NOT installed, NOT executed)**
Checked: 2026-12-24 (WIB), VM only, free only, no payment/card/top-up, no API key entered.

## Why blocked

A shallow clone was started after the GitHub/README check below. While it was
downloading (about 91 MB received, working tree not yet checked out), the
system execution-risk check flagged the delivered content. Per system
security notice, its content must not be run, cloned further, installed,
imported, tested, or built, and no exception may be made without explicit
user approval. The clone process was stopped.

Therefore:

- The clone at `repo/` is **partial** (only `.git` data, no checked-out files).
- No venv was created, no dependencies installed, no Docker build run.
- `setup.py` / `pyproject.toml` / `requirements.txt` / `scripts/` were **not**
  inspected locally and no install hooks were assessed, because checkout did
  not complete and processing is blocked. No safety claim is made either way.
- No API key was requested, entered, or stored; no `.env` created.
- No Whisper/SenseVoice/LLM model was downloaded.

To proceed, the user must explicitly approve going ahead despite the
execution-risk flag. Until then this stays blocked/code-only, and the partial
clone should either be completed under that approval or removed.

## Source check (GitHub page, crawled 2026-12-24 03:59 UTC)

- Repo: https://github.com/zhouxiaoka/autoclip (public, not archived, not a fork)
- Description: open-source OpusClip alternative, local-first AI clipping and
  MCP server, zero subscriptions
- License: MIT
- Stars: 24,951 · Forks: 3,075 · Watchers: 75 (at check time)
- Created: 2025-07-08 · Default branch: `main` · Commits: 2,108 ·
  Releases: 46 · Tags: 69
- Current commit at check: `eaa55599758d0ecb767481124d7c2dfcb835bf59`
  (matches `git ls-remote` HEAD before cloning)
- Activity: very active. Latest desktop release found: **v1.8.2 on
  2026-12-23**; v1.8.1 on 2026-12-21/22, v1.8.0 on 2026-12-20.
  PyPI package `autoclip-mcp` latest seen: **1.8.1** (uploaded 2026-12-22),
  wheel 47.4 MB, sdist 47.1 MB, with provenance. So the CLI/MCP version lags
  the desktop release by one patch at check time.
- Root files/dirs seen on GitHub: `backend/`, `frontend/`, `src-tauri/`,
  `docker/`, `docs/`, `packaging/`, `prompt/`, `scripts/`, `skills/`,
  `templates-catalog/`, `Dockerfile`, `docker-compose.yml`, `env.example`,
  `pyproject.toml`, `requirements.txt`, `setup.py`, `server.json`,
  `.mcp.json`, `LICENSE`, `README.md`.
- Maintained solo, per README; fast release cadence, expect churn. Pin a
  version before building a workflow on it.

## What it is (from README)

Turn a video link, local file, or live-stream replay into ready-to-post short
clips: finds moments, tracks/reframes the speaker, burns captions, generates
covers and post copy, exports for TikTok/Shorts/Reels/YouTube/Douyin/
Xiaohongshu/Bilibili. Cutting and rendering are local. Built with FastAPI,
React, Tauri, FFmpeg, yt-dlp, Whisper, and FunASR.

Three routes: desktop app (Apple Silicon macOS / Windows x64 only, no Linux
desktop), CLI/MCP for agents, Docker self-hosted web UI for Linux.

## Requirements / limits (honest)

- CLI/MCP: Python 3.10+ (3.11 recommended) and FFmpeg. VM has Python 3.12.3
  and ffmpeg 9.1 — compatible on paper, unverified by running it.
- **Model/API key:** clip picking uses a language model. Options per README:
  bring your own cloud API key (provider charges apply), or run fully offline
  with Ollama / LM Studio plus local Whisper / SenseVoice, or a zero-key split
  workflow where an external coding agent reads the transcript and writes the
  cut plan while AutoClip ingests/renders. No key was entered in this check.
  The bundled MCP config forwards an `AUTOCLIP_API_KEY` env var; leave unset
  for zero-key/local routes. Never put a real key in docs or chat.
- **Data boundaries:** cloud analysis sends transcript text; vision models
  receive sampled frames; cloud ASR uploads audio. Local LLM + local
  transcription keeps it offline. Analytics/crash reports can be turned off
  in Settings, per README FAQ. Sponsor/provider links in the README were not
  followed; no signup, top-up, or payment was made.
- **Transcription models (not downloaded):** sources with existing subtitles
  are fastest. Otherwise local Whisper/SenseVoice or cloud ASR. Reference
  sizes: faster-whisper `base` model about 140–150 MB download, roughly
  500 MB RAM in use; SenseVoiceSmall int8 about 234 MB. Release-note
  summaries mention a first-use local transcription component download of
  about 220 MB for the desktop app. Larger Whisper models grow quickly
  (small about 500 MB, medium about 1.5 GB) — do not download those on this
  VM without a decision. Indonesian is within Whisper's language set;
  SenseVoiceSmall covers zh/en/ja/ko/yue, so it is not the Indonesian route.
- **VM fit:** CPU-only, about 7.8 GB RAM total and tight at check time
  (about 0.2 GB available), 78 GB disk free. Rendering is ffmpeg/CPU work;
  long videos and animated templates will be slow and memory-bound. A local
  LLM via Ollama would compete for the same RAM. The zero-key ingest/render
  split or an existing-subtitle source is the realistic free route here.
- **Known Linux caveat from a Dec 2026 hands-on review of v1.6.5:** the
  zero-key ingest worked, but render stopped on a missing CJK font for hook
  text; newer releases mention a bundled font fallback, unverified here.
- Desktop installers are not relevant to this Linux VM. Windows build is
  unsigned per README; macOS build is signed/notarized per README.

## Install path / sizes

- Intended clone: `~/workspace/custom-skills/6-tools-ai-gratis-github/autoclip/repo`
  (`git clone --depth 1`, stopped early due to the flag)
- Partial clone size on disk: **about 91 MB** (incomplete `.git` only;
  full repo size not measured. A late-Nov 2026 GitHub API snapshot put the
  repo at about 124,683 KB, and it has grown since with template catalogs.)
- PyPI wheel size for reference: 47.4 MB (`autoclip-mcp` 1.8.1)
- Venv: none (0 MB) — blocked before install
- Models downloaded: none (0 MB)

## How to run

Not runnable yet (blocked, see above). If the user explicitly approves
proceeding despite the flag, the intended shape is: complete the shallow
clone, inspect `pyproject.toml` / `requirements.txt` / `setup.py` / `scripts/`
before running anything, create a venv inside this tool folder, install only
if the dependency size/time is reasonable (target under about 1.5 GB), verify
with the CLI version/help command, and test zero-key ingest with an existing
subtitle file before any model download or API-key use.

## Verification proof

- `git ls-remote https://github.com/zhouxiaoka/autoclip.git HEAD` →
  `eaa55599758d0ecb767481124d7c2dfcb835bf59 HEAD`
- GitHub page details above (stars/license/commit/releases) read 2026-12-24.
- PyPI `autoclip-mcp` 1.8.1 file sizes read 2026-12-24.
- Runtime verification (version/help/import): **not performed — blocked by
  the execution-risk flag.** No claim of working installation is made.

## Remaining

1. User decision: approve proceeding despite the execution-risk flag, or
   leave blocked and remove the partial 91 MB clone.
2. If approved: finish clone, inspect install files, venv install with
   size/time measurement, CLI version/help verification, zero-key test with
   subtitles, font check for hook text.
3. Model route decision for real use: existing subtitles + zero-key split,
   local Whisper base (about 150 MB), or a free cloud key route. None chosen
   or entered so far.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED + VERIFIED**. Clone lengkap `repo/` 379 MB, venv `venv/` 734 MB, total folder 1,3 GB.
- `venv/bin/autoclip --version` -> `autoclip 1.8.2`; `--help` menampilkan produce/ingest/render/run/doctor/mcp.
- faster-whisper terinstall, model Whisper `base` terdownload di `models/` 142 MB dan berhasil dimuat CPU int8.
- `autoclip --data-dir ./data doctor`: ffmpeg OK, whisper OK, model LLM belum dikonfigurasi (tidak ada API key dimasukkan; pakai jalur zero-key ingest/render).
- Jalankan: `autoclip/venv/bin/autoclip --data-dir autoclip/data ingest <video>` lalu `render` dengan JSON rencana potong.
