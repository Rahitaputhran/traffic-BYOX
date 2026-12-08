# Automated Tests (`tests/`)

## Purpose
Holds automated unit and integration tests for modules in `src/` (for example vehicle counting logic, PCU density weighting, Congestion Index calculation, route scoring, and FastAPI endpoints).

## How to Run
From the repository root:

```powershell
pytest tests
```

## Naming Convention
Name test files `test_<module>.py` (for example `test_congestion_index.py` or `test_api_health.py`) so `pytest` discovers them automatically.
