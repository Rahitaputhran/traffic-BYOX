# traffic-BYOX

**AI-Based Traffic Analysis and Decision-Support System** — turning live and recorded traffic camera feeds into real-time vehicle counts, density/speed metrics, congestion hotspot alerts, and alternative route recommendations.

---

## Project Structure

```text
traffic-BYOX/
├── .gemini/
│   └── personas/                           # AI review personas (PM, Architect, Programmer, Tester)
├── docs/
│   ├── 00_INDEX.md                         # Master documentation map
│   ├── 10_DISCOVERY/                       # Problem discovery (DISCOVERY.md)
│   ├── 20_ACTIVE_SPECS/                    # Requirements (requirements.md, PRIORITIZING_REQUIREMENTS.md)
│   ├── 30_ARCHITECTURE/                    # System design doc & architecture diagrams
│   ├── 40_RESEARCH_AND_BRAINSTORMING/      # Dataset & model research (research.md)
│   └── README.md
├── notes/
│   ├── daily-team-commitment-tracker.md    # Daily team commitments & follow-ups
│   └── README.md
├── src/
│   ├── vision/                             # Video ingestion, YOLO, ByteTrack, speed & density
│   ├── analytics/                          # Congestion Index, hotspots, forecasting & routing
│   ├── api/                                # FastAPI REST + /ws/live WebSocket backend
│   ├── frontend/                           # React + Leaflet + Chart.js dashboard
│   └── README.md
├── tests/
│   └── README.md                           # Automated unit & integration tests
├── .gitignore
├── AGENTS.md                               # Team & AI agent rules + review workflow
└── README.md
```

---

## Folder Index

| Folder | Why It Exists | Link |
|---|---|---|
| `docs/` | Lifecycle-organized discovery, requirements, architecture, and research | [docs/README.md](docs/README.md) |
| `notes/` | Team meeting notes and daily commitment tracker | [notes/README.md](notes/README.md) |
| `src/` | Application source code (`vision`, `analytics`, `api`, `frontend`) | [src/README.md](src/README.md) |
| `tests/` | Automated `pytest` suite covering `src/` | [tests/README.md](tests/README.md) |
| `.gemini/personas/` | AI critique personas for self-review before team review | [AGENTS.md](AGENTS.md) |

---

## Quick Start

1. **Read the core specs:** Start with [docs/00_INDEX.md](docs/00_INDEX.md), [requirements.md](docs/20_ACTIVE_SPECS/requirements.md), [PRIORITIZING_REQUIREMENTS.md](docs/20_ACTIVE_SPECS/PRIORITIZING_REQUIREMENTS.md), and [design-doc.md](docs/30_ARCHITECTURE/design-doc.md).
2. **Set up Python 3.11+:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. **Run tests (once added under `tests/`):**
   ```powershell
   pytest tests
   ```

---

## Review Workflow (3-Person Team + AI Personas)

- **No mentor gatekeeping:** Do **not** send `docs/` or `README.md` files to mentors for review—mentors are not team members or reviewers.
- **Internal peer review:** Yashwanth, Thanmayee, and Shahibha review each other's pull requests and docs directly within the 3-person team.
- **AI persona critique + human verification:** Run your draft docs/code past the 4 AI personas in `.gemini/personas/` (`product-manager.md`, `architect.md`, `programmer.md`, `tester.md`), then **verify the AI output yourself** (check rendered Markdown, diagram images, and line completeness) before committing.

---

## Git Branch Guide

| Branch | Current Purpose / Contents | Recommended Action |
|---|---|---|
| `Develop` | Primary team integration branch (current active branch) | Merge reviewed PRs here after 3-person peer review |
| `main` | Stable milestone baseline | Merge tested releases from `Develop` |
| `feature/documentation` | Earlier doc & scaffold cleanup branch | Sync or retire once merged into `Develop` |
| `feature/project-specifications` | Earlier `PROJECT_REQUIREMENTS.md` & `ACTIVE_SPECS.md` | Keep consolidated in `docs/20_ACTIVE_SPECS/` and retire |
| `feature/research` | Research notes & mind map (`RESEARCH_AND_BRAINSTORMING.md`) | Migrate into `docs/40_RESEARCH_AND_BRAINSTORMING/research.md` and retire |
| `feature/team-tracker` | Original daily team commitment tracker | Tracked in `notes/daily-team-commitment-tracker.md` |
| `capture/data` | Prototype capture scripts (`sender-prototype`, `receiver-prototype`, `test-data-*`) | Refactor usable code into `src/vision/` & `src/api/` |
| `yashwanth-branch` | Early Flask/OpenCV `sender.py` prototype | Refactor into `src/vision/` if still needed |
| `shahibha` | Teammate working branch | Branch new work from updated `Develop` |
