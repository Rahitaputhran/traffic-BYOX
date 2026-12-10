# Automated Tests (`tests/`)

## Purpose
Automated unit and integration tests for `src/vision/` and `src/analytics/` using Python's standard `unittest` framework (also compatible with `pytest`).

## How to Run
From the repository root (`traffic-BYOX/`):

```powershell
python -m unittest discover -s tests -v
```

Or with `pytest` (if installed):

```powershell
pytest tests -v
```
