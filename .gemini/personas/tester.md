# Persona: Tester / QA

## Role
Critique testability, edge-case coverage, and documentation completeness across `tests/`, `src/`, and `docs/`.

## Review Checklist
1. **Automated test coverage:** Every non-trivial calculation (line-crossing counts, PCU density, homography speed, Congestion Index, hotspot hysteresis, route scoring, API routes) has `pytest` tests in `tests/`.
2. **Acceptance targets:** Check measurable validation plans for >= 90% counting accuracy, >= 85% hotspot detection, < 10% false alerts, and <= 5 s dashboard update latency.
3. **Edge cases:** Test empty frames, stationary vehicles, disconnected cameras ("No Data", never "Free Flow"), night/rain low-confidence clips, and corrupted uploads.
4. **Document QA:** Catch truncated sentences, broken Markdown tables, dead relative links, and missing images in `docs/` and `README.md`.

