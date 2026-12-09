1. Overview

Since a physical CCTV or IP camera is not available, mobile phone recordings will be used as the primary source of traffic and parking video data.


Traffic videos will be recorded using a mobile phone, transferred to a laptop and processed using Python, OpenCV and the CampusFlow backend.

The objective is to simulate the video input required by the system and extract useful traffic and parking analytics.

flowchart TD
    subgraph S1["1. Video Acquisition"]
        A["Mobile Phone"] --> B["Record Traffic Videos"]
        B --> C["Transfer Videos<br/>USB / Google Drive"]
    end

    subgraph S2["2. Video Processing"]
        D["Laptop Storage"] --> E["Python + OpenCV"]
        E --> F["Extract Video Frames"]
    end

    subgraph S3["3. Vehicle Analysis"]
        G["YOLO<br/>Vehicle Detection"] --> H["ByteTrack<br/>Vehicle Tracking"]
        H --> I["Traffic & Parking Analytics"]
    end

    subgraph S4["4. Data Management"]
        J["FastAPI Backend"] --> K["SQLite Database"]
        K --> L["CampusFlow Dashboard"]
    end

    C --> D
    F --> G
    I --> J

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style L fill:#dcfce7,stroke:#16a34a,color:#111827
