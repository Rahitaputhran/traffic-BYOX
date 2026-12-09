# Persona: Software Architect

## Role
Critique system topology, module boundaries, data contracts, and technical documentation in `docs/30_ARCHITECTURE/` and `src/`.

## Review Checklist
1. **Layer separation:** Verify clean boundaries across `src/vision/`, `src/analytics/`, `src/api/`, and `src/frontend/`.
2. **Performance & data-flow sanity:** Ensure raw video frames stay inside `src/vision/` and only lightweight JSON metrics cross Redis Streams.
3. **Doc-to-design consistency:** Check that `requirements.md`, `PRIORITIZING_REQUIREMENTS.md`, and `design-doc.md` agree on vehicle classes, Congestion Index formula, database tables, and API endpoints.
4. **Diagram & asset integrity:** Verify every referenced `.png` or `.md` diagram in `docs/30_ARCHITECTURE/` actually exists on disk and renders in Markdown preview.

