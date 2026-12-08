# Source Code (`src/`)

## Purpose
All production application code for **traffic-BYOX**, grouped into four clear modules matching the architecture in [design-doc.md](../docs/30_ARCHITECTURE/design-doc.md):

| Folder | Role | Tech Stack |
|---|---|---|
| `vision/` | Video ingestion, YOLO vehicle detection, ByteTrack tracking, line/zone counts, PCU density, homography speed | Python 3.11, OpenCV, Ultralytics YOLO, ByteTrack |
| `analytics/` | Congestion Index, hotspot detection, TimescaleDB storage, route recommendation | Python 3.11, Redis Streams, NetworkX/OSMnx, Pandas |
| `api/` | REST endpoints (`/api/*`) and live WebSocket (`/ws/live`) | FastAPI, Uvicorn, Pydantic |
| `frontend/` | Interactive congestion map, camera feeds, alerts, and reports | React, Leaflet, Chart.js |

## Architecture Note
Keep frame decoding, detection, and tracking together inside `src/vision/`—publish only lightweight JSON zone/line metrics over Redis Streams, not raw video frames.
