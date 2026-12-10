# CampusFlow (`traffic-BYOX`)

**Atria University Main Gate Congestion Analysis & Simulation System (P1)** — turning prerecorded gate clips and sample images into OpenCV object detections, an area-weighted mathematical Congestion Index, and fast deterministic gate-management recommendations.

---

## Project Structure

```text
traffic-BYOX/
├── .agents/
│   ├── agents.md                           # Harness-agnostic agent entry guide
│   ├── memory.md                           # Cross-session project decisions & memory
│   ├── personas/                           # Narrow specialist AI personas
│   ├── protocol/                           # Plan-first & PR review protocols
│   ├── skills/                             # Domain skills (OpenCV, Python testing)
│   └── templates/                          # Plan, meeting-note, and PRD templates
├── docs/
│   ├── 00_INDEX.md                         # Master documentation map
│   ├── 10_DISCOVERY/                       # Atria gate discovery & field-count template
│   ├── 20_ACTIVE_SPECS/                    # Locked P1 PRD (prd.md)
│   ├── 30_ARCHITECTURE/                    # P1 design doc, math model, Mermaid flow
│   ├── 40_RESEARCH_AND_BRAINSTORMING/      # OpenCV, Haar cascades, Type One model notes
│   ├── 50_SCRATCHPAD/                      # Plan-first AI plans & '>' review notes
│   └── 99_ARCHIVE/                         # Deferred city/stadium-scale specs
├── notes/
│   ├── daily-team-commitment-tracker.md    # Evidence-backed team commitments
│   └── 2026-12-10-mentor-session.md        # Wispr Flow mentor session transcript
├── src/
│   ├── vision/                             # Frame extraction & OpenCV static detection
│   ├── analytics/                          # Congestion math model, decision engine, simulator
│   ├── api/                                # Reserved for P2/P3 API layer
│   └── frontend/                           # Reserved for P2/P3 UI layer
├── tests/                                  # Automated unittest / pytest test suite
├── AGENTS.md                               # Team & AI agent rules
├── requirements.txt                        # Python dependencies
└── README.md
```

---

## Quick Start (Single Laptop)

1. **Create and activate a virtual environment (Python 3.11+):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Run the automated tests:**
   ```powershell
   python -m unittest discover -s tests -v
   ```
3. **Run OpenCV static detection on 10 sample images:**
   Place up to 10 `.jpg`/`.png` gate images in `data/sample_images/` (or pass `--generate-demo` to create synthetic test frames locally):
   ```powershell
   python -m src.vision.static_detector --input-dir data/sample_images --output-dir outputs/detections
   ```
4. **Extract sample frames from a prerecorded `.mp4` clip (Yashwanth's capture workflow):**
   ```powershell
   python -m src.vision.video_reader --video path/to/atria_gate_clip.mp4 --output-dir data/sample_images --max-frames 10
   ```
5. **Run the 8:00–8:45 AM Congestion Model & Decision Simulation:**
   ```powershell
   python -m src.analytics.simulator --output-dir outputs/simulation
   ```

---

## Git Workflow

- **Integration branch:** `Develop` (all PRs target `Develop`; `main` holds milestone baselines).
- **No direct commits to `Develop`:** Create a `feature/<topic>` or `chore/<topic>` branch from `Develop`, use conventional commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`), review across Yashwanth, Thanmayee, and Shahibha, merge via PR, and delete the feature branch.
- **No mentor gatekeeping:** Team members review PRs and docs internally using `.agents/personas/` + manual verification.
