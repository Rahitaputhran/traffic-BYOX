# AGENTS.md — Team & AI Agent Guidelines

## Project Overview
**CampusFlow (`traffic-BYOX`)** is a single-laptop traffic analysis and congestion simulation tool scoped to **Atria University's Main Gate (8:00–8:45 AM peak window)** using Python 3.11+, OpenCV static detection, mathematical congestion modeling, and deterministic decision recommendations.

*(Canonical agent workspace also lives in [.agents/agents.md](.agents/agents.md) with cross-session memory in [.agents/memory.md](.agents/memory.md).)*

## Source of Truth
- Master docs index: [docs/00_INDEX.md](docs/00_INDEX.md)
- Discovery & field counts: [docs/10_DISCOVERY/DISCOVERY.md](docs/10_DISCOVERY/DISCOVERY.md)
- Active P1 PRD & box color contract: [docs/20_ACTIVE_SPECS/prd.md](docs/20_ACTIVE_SPECS/prd.md)
- P1 System & math design: [docs/30_ARCHITECTURE/design-doc.md](docs/30_ARCHITECTURE/design-doc.md)
- Research notes: [docs/40_RESEARCH_AND_BRAINSTORMING/research.md](docs/40_RESEARCH_AND_BRAINSTORMING/research.md)
- Plans & scratchpad: [docs/50_SCRATCHPAD/README.md](docs/50_SCRATCHPAD/README.md)

## Agent Workflow & Personas
1. **Plan first:** For non-trivial tasks or issues, write a plan in `docs/50_SCRATCHPAD/`, review using `>` quote markers, then implement in a fresh session.
2. **Use specialist personas in `.agents/personas/`:** Pick the right expert before each task (`opencv-expert.md`, `math-modeler.md`, `python-developer.md`, `requirements-analyst.md`, `repository-guardian.md`, `test-specialist.md`, `project-manager.md`).
3. **Verify AI output manually:** Read and understand every generated line, check rendered Markdown/Mermaid diagrams, and run `python -m unittest discover -s tests -v` (or `pytest tests`) before opening a PR.

## Engineering & Git Rules
1. Keep docs in `docs/`, transcripts/trackers in `notes/`, code in `src/`, and tests in `tests/`.
2. Never store faces or number plates, and never commit `.env`, secrets, PII, model weights (`*.pt`, `*.onnx`), or video binaries (`*.mp4`, `*.avi`).
3. **Never push directly to `Develop` or `main`:** Branch `feature/<topic>` or `chore/<topic>` from `Develop`, use conventional commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`), get 3-person team review, merge via PR, then delete the branch.
