# AGENTS.md — Team & AI Agent Guidelines

## Project Overview
**traffic-BYOX** is an AI-Based Traffic Analysis and Decision-Support System (Python 3.11 + FastAPI + YOLO/ByteTrack + React/Leaflet).

## Source of Truth
- Master docs index: [docs/00_INDEX.md](docs/00_INDEX.md)
- Discovery: [docs/10_DISCOVERY/DISCOVERY.md](docs/10_DISCOVERY/DISCOVERY.md)
- Requirements & Priority Scope: [docs/20_ACTIVE_SPECS/requirements.md](docs/20_ACTIVE_SPECS/requirements.md), [docs/20_ACTIVE_SPECS/PRIORITIZING_REQUIREMENTS.md](docs/20_ACTIVE_SPECS/PRIORITIZING_REQUIREMENTS.md)
- System design: [docs/30_ARCHITECTURE/design-doc.md](docs/30_ARCHITECTURE/design-doc.md)

## Review & Quality Policy
1. **No mentor gatekeeping:** Do not ask mentors to review docs or READMEs. All reviews happen within the 3-person team (Yashwanth, Thanmayee, Shahibha).
2. **Use AI personas in `.gemini/personas/`:**
   - [product-manager.md](.gemini/personas/product-manager.md)
   - [architect.md](.gemini/personas/architect.md)
   - [programmer.md](.gemini/personas/programmer.md)
   - [tester.md](.gemini/personas/tester.md)
3. **Verify AI output manually:** Never accept AI edits blindly—always open rendered Markdown, check diagram paths, and confirm no text is truncated.

## Engineering Rules
1. Keep docs in `docs/`, team notes/trackers in `notes/`, code in `src/`, and tests in `tests/`.
2. Never send raw video frames over Redis—publish only JSON traffic metrics.
3. Never store faces or number plates; keep only anonymous aggregated metrics.
4. Never commit `.env`, `node_modules/`, model weights (`*.pt`, `*.onnx`), or video binaries (`*.mp4`, `*.avi`).
5. Work on `feature/<topic>` branches from `Develop` and run `pytest tests` before merging.
