# traffic-BYOX

**AI-Based Traffic Analysis and Decision-Support System** — turning live and recorded traffic camera feeds into real-time vehicle counts, density/speed metrics, congestion hotspot alerts, and alternative route recommendations.

---

## Project Structure

```text
traffic-BYOX/
├── docs/
│   ├── 00_INDEX.md                         # Master documentation map
│   ├── 10_DISCOVERY/                       # Problem definition & early ideas
│   ├── 20_ACTIVE_SPECS/                    # Validated PRD (prd.md)
│   ├── 30_ARCHITECTURE/                    # System design doc & architecture diagram
│   ├── 40_RESEARCH_AND_BRAINSTORMING/      # Dataset & model research notes
│   └── README.md
├── notes/
│   └── README.md                           # Team meeting notes & commitment tracker
├── src/
│   ├── vision/                             # Video ingestion, YOLO, ByteTrack, speed & density
│   ├── analytics/                          # Congestion Index, hotspots, forecasting & routing
│   ├── api/                                # FastAPI REST + /ws/live WebSocket backend
│   ├── frontend/                           # React + Leaflet + Chart.js dashboard
│   └── README.md
├── tests/
│   └── README.md                           # Automated unit & integration tests
├── .gitignore
├── AGENTS.md                               # Contributor & AI agent rules
└── README.md
```

---

## Folder Index

| Folder | Why It Exists | Link |
|---|---|---|
| `docs/` | Lifecycle-organized requirements, design doc, architecture diagram, and research | [docs/README.md](docs/README.md) |
| `notes/` | Meeting notes and daily team commitment logs | [notes/README.md](notes/README.md) |
| `src/` | Application source code (`vision`, `analytics`, `api`, `frontend`) | [src/README.md](src/README.md) |
| `tests/` | Automated `pytest` suite covering `src/` | [tests/README.md](tests/README.md) |

---

## Quick Start

1. **Read the core specs:** Start with [docs/00_INDEX.md](docs/00_INDEX.md), [prd.md](docs/20_ACTIVE_SPECS/prd.md), and [design-doc.md](docs/30_ARCHITECTURE/design-doc.md).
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

## Branching Guide

- Keep `Develop` as the shared integration branch and `main` for stable milestones.
- Create new work as `feature/<short-topic>` branched from `Develop`.
- Put team logs in `notes/`, docs in `docs/`, code in `src/`, and tests in `tests/`.
