# AGENTS.md — Repository Rules

## Project Overview
**traffic-BYOX** is an AI-Based Traffic Analysis and Decision-Support System (Python 3.11 + FastAPI + YOLO/ByteTrack + React/Leaflet).

## Source of Truth
- Master docs index: [docs/00_INDEX.md](docs/00_INDEX.md)
- Requirements: [docs/20_ACTIVE_SPECS/prd.md](docs/20_ACTIVE_SPECS/prd.md)
- System design: [docs/30_ARCHITECTURE/design-doc.md](docs/30_ARCHITECTURE/design-doc.md)

## Rules
1. Keep docs in `docs/`, team notes/trackers in `notes/`, code in `src/`, and tests in `tests/`.
2. Never send raw video frames over Redis—publish only JSON traffic metrics.
3. Never store faces or number plates; keep only anonymous aggregated metrics.
4. Never commit `.env`, `node_modules/`, model weights (`*.pt`, `*.onnx`), or video binaries (`*.mp4`, `*.avi`).
5. Work on `feature/<topic>` branches from `Develop` and run `pytest tests` before pushing.
