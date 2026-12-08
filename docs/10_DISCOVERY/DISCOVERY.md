
# Discovery
## AI-Based Traffic Analysis and Decision-Support System

This folder records what the team learned before writing the specifications: who the users are, what problems they face, what we are assuming, and what we still need to find out.

| Related Document | Folder |
|---|---|
| Requirements (prioritised P0 / P1 / P2) | `20_ACTIVE_SPECS/requirements.md` |
| System Design | `30_ARCHITECTURE/design-doc.md` |
| Research and Brainstorming | `40_RESEARCH_*/research.md` |

---

## 1. Problem in One Line

During events and peak hours, traffic authorities cannot see early enough where congestion is forming, how bad it is, and which alternative routes can take the extra load, so they react after the jam has already formed.

---

## 2. Stakeholders and Users

| User | What They Do | Current Pain Point | What They Need From the System |
|---|---|---|---|
| Traffic Control Room Operator | Watches camera feeds and coordinates response | Too many feeds to watch; must judge congestion by eye | Counts, congestion levels and alerts for every camera on one screen |
| Traffic Police Officer (Field) | Carries out diversions on the ground | Diversion decisions are made without data | A clear recommended route and the reason for it |
| Traffic Manager / Planner | Plans arrangements for events and peak hours | No records of past congestion to plan from | Peak hours, recurring hotspots and downloadable reports |
| Venue / Event Management | Coordinates parking and entry with authorities | Does not know the expected traffic load or where queues will form | Historical load and parking-entrance build-up for past events |
| System Administrator | Sets up and maintains the system | Each camera views a different area | A way to add cameras and mark zones and counting lines |

---

## 3. Key Scenario: Stadium Exit After a Match

### Today

- The match ends and thousands of vehicles leave within 20–30 minutes.
- The main exit road jams first. Officers there notice it only when queues are already long.
- A diversion is chosen from experience and announced by radio.
- The diversion road may also become overloaded, because nobody can see its current state.
- After the event, no data is kept, so the next event is planned the same way.

### With the Proposed System

- Cameras at each exit count outgoing vehicles and measure density and speed.
- The main exit zone turns Heavy, then stays Heavy past the set duration, and the system marks it as a hotspot.
- The operator receives an alert and sees that the secondary exit road is still at Free Flow.
- The system recommends the secondary road with its expected load and travel time; the manager approves it.
- All metrics are stored, so the next event's plan can use this event's peak times and hotspots.

---

## 4. Pain Points Found

| # | Pain Point | Who It Affects | Evidence |
|---|---|---|---|
| 1 | Congestion is noticed only after queues have formed | Operators, field officers | Monitoring depends on people watching feeds or standing at junctions |
| 2 | Manual vehicle counting is slow and does not scale | Planners | Counts are done by hand, if at all |
| 3 | Camera feeds are watched separately, with no combined view | Operators | Each camera is a separate screen; nothing summarises them |
| 4 | Diversions move congestion to neighbouring roads | Field officers, residents | Barricades and closures have no data on the alternative road |
| 5 | Parking queues spill onto main roads | Venue management, police | Attendants cannot see the surrounding road |
| 6 | Public advisories go out of date quickly | Commuters, police | Advisories are issued once and not refreshed |
| 7 | Past events are not recorded or compared | Planners | No stored counts, so recurring problems repeat |

---

## 5. Opportunity Statements

- How might we show operators where congestion is starting before it spreads?
- How might we turn existing CCTV footage into counts and congestion levels without extra hardware?
- How might we give field officers a diversion route they can trust, with a reason?
- How might we help planners use past events to prepare for the next one?

---

## 6. Assumptions to Validate

| # | Assumption | Risk If Wrong | How We Will Check |
|---|---|---|---|
| 1 | Suitable traffic footage is available for development | Cannot build or test the system | Collect recorded videos early; use public datasets if needed |
| 2 | Footage quality (resolution, angle, lighting) is good enough for detection | Low accuracy, especially at night | Test YOLO on day, night and crowded clips |
| 3 | Pretrained YOLO detects Indian traffic well enough | Missed two-wheelers and auto-rickshaws | Measure detection per class; plan custom training if needed |
| 4 | ByteTrack keeps IDs stable in dense traffic | Double counting | Compare system counts with manual counts on the same clip |
| 5 | Cameras can be calibrated for speed in km/h | Speed and Congestion Index unavailable | Mark known road distances in test footage; fall back to count-based levels |
| 6 | Thresholds of 20 and 40 vehicles suit our test zones | Wrong congestion levels | Check thresholds against footage of known light, busy and jammed roads |
| 7 | Road network data (roads, distances, restrictions) can be entered manually for a venue | No route recommendations | Build the graph for one real venue as a trial |
| 8 | Authorities will review recommendations before acting | Unsafe automatic diversions | Keep a mandatory approval step in the design |
| 9 | Live camera access can be authorised | Only recorded video can be demonstrated | Request permission early; demo on recorded footage otherwise |

---

## 7. Constraints

- **Hardware:** Development on laptops; a GPU is optional but needed for near real-time processing.
- **Input:** Recorded videos first; live CCTV only if access is authorised.
- **No New Hardware:** The system uses existing or recorded camera footage only.
- **Privacy:** No faces or number plates are stored; only anonymous traffic metrics are kept.
- **Out of Scope:** Automatic signal control, number-plate recognition, fines, public navigation apps and pedestrian analysis.
- **Team and Time:** A student project timeline, so features are delivered in priority order (P0 first).

---

## 8. Candidate Data Sources

| Source | Use | Note |
|---|---|---|
| Recorded footage from target locations (college gate, nearby roads) | Main test data | Record only with permission |
| COCO-pretrained YOLO models | Starting detector | Includes car, motorcycle, bus and truck; no auto-rickshaw class |
| India Driving Dataset (IDD) | Fine-tuning for Indian vehicle types | Includes auto-rickshaws; check licence terms before use |
| UA-DETRAC | Testing detection and tracking on traffic-camera video | Fixed-camera road footage |
| Manual counts on sample clips | Ground truth for accuracy testing | Needed to measure the 90% counting target |

---

## 9. Scope Decision

Discovery led to delivering the system in stages:

### Core Pipeline (P0)

- Detection
- Tracking
- Line and zone counting
- Count-based traffic levels
- Dashboard
- "No Data" for failed cameras

### Decision Support (P0)

- Density
- Speed
- Congestion Index
- Hotspots
- Alerts
- Alternative routes

### Planning (P1)

- Historical trends
- Peak hours
- Recurring hotspots
- Reports
- User roles
- Multiple cameras

### Extensions (P2)

- Prediction
- Parking occupancy
- External alerts and integrations

The full prioritised list is in `20_ACTIVE_SPECS/requirements.md`.

---

## 10. Success Criteria

| Measure | Target |
|---|---|
| Counting accuracy compared with a manual count | 90% or more |
| Hotspot detection rate | 85% or more |
| False alert rate | Below 10% |
| Time from congestion forming to alert | Under 60 seconds |
| Dashboard update delay | Within 5 seconds |
| Operator able to use the dashboard | With no more than one hour of training |

---

## 11. Open Questions

- [ ] Which real location will we use for the main demo and road-network trial?
- [ ] Can we get permission to record or access live camera footage there?
- [ ] Do we train a custom model for auto-rickshaws, or merge them into an existing class for the first version?
- [ ] What hotspot duration should trigger an alert (for example 2, 5 or 10 minutes)?
- [ ] Which roads near the demo venue must never receive diverted traffic (hospital and emergency routes)?
- [ ] Will the dashboard charts use Recharts / Chart.js in React, or Matplotlib / Plotly on the server?

---

## 12. Key Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Speed calibration takes longer than planned | Congestion Index delayed | Ship count-based levels first (Stage 1) |
| Poor accuracy at night or in heavy rain | Wrong counts and false alerts | Test early; report accuracy by condition |
| No GPU available | Slow processing of video | Process recorded video offline; use smaller YOLO models |
| No live camera access | Cannot show real-time use | Simulate a live feed by streaming recorded video |
| Road-network data is incomplete | Weak route recommendations | Model one venue's roads carefully rather than many roughly |

---

**Document Status:** Discovery and validation

**Project:** AI-Based Traffic Analysis and Decision-Support System
