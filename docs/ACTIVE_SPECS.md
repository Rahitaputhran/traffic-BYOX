# Problem Statement - 1

## The core problem
At places where large numbers of people gather, a sudden rise in vehicles causes heavy congestion during peak hours and events. Traffic authorities have no clear, data-driven way to see where the congestion is or to manage it effectively.

## Causes of the congestion
- Vehicle numbers rise suddenly at the same time
- Road capacity is limited
- There aren't enough parking facilities
- Traffic is spread unevenly, so some roads are overloaded while others are underused

## Why current methods fall short
- Traffic is monitored manually, which is slow and limited to what people can see
- Temporary diversions are made only after congestion has already formed
- Surveillance systems are separate and not connected to each other
- There is no single, data-driven view of overall traffic conditions

**Result:** traffic managers find it hard to spot congestion hotspots and to control vehicle movement effectively.

## What needs to be built
An AI-based traffic analysis and decision-support system that uses computer vision to:

1. **Detect** vehicles
2. **Track** vehicles
3. **Count** vehicles
4. **Estimate traffic density**
5. **Estimate vehicle speed**
6. **Identify congestion hotspots**
7. **Analyse historical traffic patterns**
8. **Recommend alternative routes**

## Goal
To help traffic authorities improve traffic flow by giving them accurate, data-driven information and recommendations in place of manual, reactive decisions.


# Problem Statement - 2

# Problem Statement

**Background**
Stadiums, concert venues, religious places, educational institutions and commercial areas attract large numbers of vehicles during peak hours and mass gatherings. Vehicle numbers rise sharply in a short time, but road capacity and parking stay limited. The result is severe congestion.

**The Problem**
Traffic authorities cannot accurately find out, in time:
- where congestion is forming,
- how severe it is,
- how traffic is spread across nearby roads, and
- which alternative routes vehicles could use.

Because of this, congestion is handled only after it has already built up, not managed before it gets worse.

**Limitations of the Current Approach**
- **Manual monitoring:** this depends on human observation, which is slow, error-prone and limited in coverage.
- **Temporary diversions:** these are reactive decisions made without supporting data.
- **Separate surveillance systems:** cameras record footage, but the footage is not analysed or combined into a single view.
- **No use of historical data:** past traffic patterns are not studied to predict or prevent congestion.

**Need**
Traffic authorities need an AI-based traffic analysis and decision-support system that uses computer vision to turn camera footage into useful traffic information. The system should:

1. Detect, track and count vehicles
2. Estimate traffic density and vehicle speed
3. Identify congestion hotspots
4. Analyse historical traffic patterns
5. Recommend suitable alternative routes

**Objective**
Give traffic authorities a single, data-driven view of traffic conditions. This will let them make timely, informed decisions that reduce congestion and improve the flow of traffic.


# Problem Statement - 3

## Summary

High-traffic locations such as stadiums, concert venues, religious places, educational institutions, and commercial areas frequently experience severe vehicle congestion during peak hours and mass gatherings.

## Background

Sudden increases in vehicle movement, limited road capacity, inadequate parking facilities, and inefficient traffic distribution make it difficult for traffic managers to identify congestion hotspots and manage vehicle movement effectively.

Existing traffic-management arrangements often rely on:
- Manual monitoring
- Temporary diversions
- Separate surveillance systems

These arrangements may not provide a unified, data-driven understanding of traffic conditions.

## Problem

Traffic authorities need a way to continuously monitor vehicle movement, understand where congestion is occurring, and evaluate possible responses before and during peak traffic periods.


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
