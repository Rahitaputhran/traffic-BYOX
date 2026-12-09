1. Overview

Since a physical CCTV or IP camera is not available, mobile phone recordings will be used as the primary source of traffic and parking video data.


Traffic videos will be recorded using a mobile phone, transferred to a laptop and processed using Python, OpenCV and the CampusFlow backend.

The objective is to simulate the video input required by the system and extract useful traffic and parking analytics.


. System Workflow

Mobile Phone
     |
     | Record Traffic Videos
     v
Video Transfer (USB / Google Drive)
     |
     v
Laptop (Video Storage)
     |
     v
Python + OpenCV
     |
     | Extract Video Frames
     v
YOLO Vehicle Detection
     |
     v
ByteTrack Vehicle Tracking
     |
     v
Traffic and Parking Analytics
     |
     v
FastAPI + SQLite
     |
     v
CampusFlow Dashboard
FastAPI + SQLite
     |
     v
CampusFlow Dashboard
