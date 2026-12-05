1. Software Requirements
- Python – Main programming language.
- OpenCV – Video processing and frame extraction.
- YOLO – Vehicle detection and classification.
- ByteTrack – Vehicle tracking across video frames.
- FastAPI – Backend development and API creation.
- SQLite – Store traffic analytics and historical records.
- React + Vite – Frontend dashboard development.
- JavaScript and CSS – Dashboard functionality and styling.
- NetworkX – Road network analysis and alternative route calculation.
- Pandas – Traffic data processing and historical analysis.
- Matplotlib / Plotly – Traffic charts and visualisation.


2. Hardware Requirements
- Laptop or desktop for development and processing.
- Webcam or CCTV footage for traffic input.
- Recorded traffic videos for testing.
- Internet connection for datasets, deployment and model downloads.
- GPU (optional) for faster video processing.
- Storage space for videos, AI models and analytical results.


3. Functional Requirements and Implementation Ideas
Module 1: Location and Video Management
- Add traffic locations such as stadiums, temples, concerts, schools, colleges and restaurants.
- Upload traffic videos through the web dashboard.
- Validate uploaded videos for supported formats and readability.
- Store video details, location and upload date.
- Allow users to select a video for traffic analysis.
- Display video processing status.
  
Module 2: Vehicle Detection
- Detect vehicles using YOLO.
- Classify vehicles into supported categories such as cars, buses, trucks and motorcycles.
- Draw bounding boxes around detected vehicles.
- Display detection confidence scores.
- Generate vehicle category counts.
- Save detection summaries and annotated video output.
  
Module 3: Vehicle Tracking and Counting
- Track detected vehicles using ByteTrack.
- Assign tracking IDs to vehicles during their tracks.
- Count vehicles crossing predefined virtual lines.
- Identify incoming and outgoing vehicle movement.
- Prevent repeated counting of the same crossing.
- Display total vehicle counts and directional movement.
  
Module 4: Traffic Density and Congestion Analysis
- Divide the road into predefined monitoring regions.
- Calculate vehicle density in each region.
- Estimate vehicle flow over time.
- Estimate speed using camera calibration when available.
- Identify congestion using vehicle density, speed and queue buildup.
- Classify traffic into Low, Medium and High congestion.
- Detect congestion hotspots.
- Display traffic status using colour indicators.
  
Module 5: Alternative Route Recommendation
- Configure a road network with connected roads and junctions.
- Store road distance, approximate capacity and restrictions.
- Analyse traffic conditions on monitored roads.
- Generate alternative routes using NetworkX.
- Compare routes based on congestion, distance and travel-time estimates.
- Rank suitable routes using a configurable scoring system.
- Identify roads that should not receive additional diverted traffic.
- Display route recommendations with reasons.
- Allow traffic managers to review and approve recommendations.
  
Module 6: Traffic Dashboard
- Display total monitored locations and analysed videos.
- Show incoming and outgoing vehicle counts.
- Display vehicle classification statistics.
- Show traffic density and congestion levels.
- Visualise congestion hotspots on a map.
- Display alternative route comparisons.
- Show uploaded and annotated traffic videos.
- Display historical traffic charts.
- Provide a simple interface for traffic managers and administrators.
  
Module 7: Historical Traffic Analysis
- Store traffic analysis results from previously processed videos.
- Compare traffic conditions across different dates and time periods.
- Identify recurring congestion hotspots.
- Analyse peak traffic hours.
- Generate historical traffic trends.
- Export traffic analysis reports as CSV or PDF.
- Support future traffic planning using historical observations.

  
4. Additional Requirements
- Implement user login and logout.
- Provide traffic manager and viewer roles.
- Restrict access to administrative functions.
- Support multiple monitored locations.
- Configure camera views and monitoring regions.
- Define vehicle entry and exit counting lines.
- Analyse parking occupancy.
- Display congestion alerts on the dashboard.
- Generate downloadable traffic reports.
- Track video processing status and errors.

  
5. Non-Functional Requirements
- Maintain reasonable vehicle detection and counting accuracy.
- Process videos within an acceptable time.
- Provide a simple and user-friendly dashboard.
- Handle invalid videos without crashing the backend.
- Support multiple locations and video records.
- Protect user accounts and uploaded files.
- Maintain a beginner-friendly and modular code structure.
- Explain why alternative routes are recommended.
- Ensure recommendations respect road restrictions and emergency access.

  
6. Communication Requirements
- Use CCTV cameras or uploaded videos as traffic input.
- Transfer video files to the backend using HTTP.
- Connect React frontend and FastAPI backend through REST APIs.
- Store traffic analytics and historical records in SQLite.
- Display analysis through a web dashboard.
- Use maps and route visualisation to display traffic conditions.
- Provide a mobile-friendly web interface for users.
- Allow traffic authorities to publish approved recommendations through official traffic channels in a future version.

  
7. API Requirements
- POST /locations – Create a monitored location.
- GET /locations – Retrieve monitored locations.
- POST /videos/upload/{location_id} – Upload a traffic video.
- POST /traffic/process/{video_id} – Process video using AI.
- GET /traffic/summary/{video_id} – Retrieve traffic analytics.
- GET /traffic/hotspots/{video_id} – Retrieve congestion hotspots.
- GET /traffic/history – Retrieve historical traffic analysis.
- POST /roads/configure/{location_id} – Configure road networks.
- POST /routes/recommend/{location_id} – Generate route recommendations.
- GET /routes/summary/{location_id} – Retrieve route comparisons.
- POST /parking/configure/{location_id} – Configure parking regions.
- POST /parking/process/{video_id} – Analyse parking occupancy.
- GET /parking/summary/{video_id} – Retrieve parking analytics.
- GET /reports/{video_id} – Retrieve or download analysis reports.

  
8. Database Requirements
- users – User details, login information and roles.
- locations – Monitored locations and their types.
- videos – Uploaded video details and processing status.
- traffic_analytics – Vehicle counts, density, speed estimates and congestion levels.
- road_segments – Connected roads, distance, capacity and restrictions.
- route_recommendations – Alternative routes, scores and recommendation details.
- parking_analytics – Parking occupancy and queue information.
  
