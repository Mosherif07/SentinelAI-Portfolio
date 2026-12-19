# SentinelAI – CCTV Tampering Detection System

## Project Overview

SentinelAI is a smart CCTV monitoring system designed to detect camera tampering and suspicious changes in surveillance video feeds.

The system uses Python and OpenCV-based computer vision techniques to identify abnormal camera conditions and generate alerts with supporting evidence.

## Key Features

- **Camera Covering Detection** – Detects when the camera view is covered.
- **Camera Movement Detection** – Identifies unexpected camera movement.
- **Video Freezing Detection** – Detects frozen or unchanged video frames.
- **Blur Detection** – Identifies unclear or blurred camera footage.
- **Darkness Detection** – Detects unusually dark camera feeds.
- **Camera Shaking Detection** – Identifies camera instability.
- **Alert and Evidence Management** – Supports recording detected events for monitoring.

## Technologies Used

- Python
- OpenCV
- NumPy
- SQLite
- React.js
- Vite
- JavaScript

## Project Structure

```text
SentinelAI/
├── backend/
│   ├── detectors/
│   ├── database/
│   └── app.py
├── frontend/
│   └── src/
├── docs/
├── models/
├── .gitignore
└── README.md
```

## How It Works

1. The system receives CCTV video frames.
2. Computer vision techniques analyse the frames.
3. The detection modules identify possible tampering activities.
4. Detected events can generate alerts and supporting evidence.
5. The frontend provides an interface for monitoring the system.

## Project Goal

To improve CCTV surveillance reliability by identifying camera tampering and helping users respond to suspicious camera conditions.

## Project Status

Under Development.

---

**Academic Project:** B.Tech Computer Science and Engineering