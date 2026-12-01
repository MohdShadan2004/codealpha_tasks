
# CodeAlpha Object Detection and Tracking

## Project Overview
This project performs real-time object detection and tracking using a webcam.

It uses the YOLOv8 pre-trained model for object detection and ByteTrack for tracking objects with unique IDs.

## Technologies Used
- Python
- OpenCV
- YOLOv8 (Ultralytics)
- ByteTrack
- NumPy

## Features
- Real-time webcam input
- Object detection
- Bounding boxes and object labels
- Object tracking with unique IDs
- Live video display

## Installation

Install the required libraries:

```bash
pip install ultralytics opencv-python numpy
```

## How to Run

Run the following command:

```bash
python object_detection.py
```

Press Q to close the webcam window.

## Project Structure

```text
CodeAlpha_ObjectDetectionAndTracking/
│
├── object_detection.py
├── webcam_test.py
├── README.md
├── models/
├── outputs/
├── videos/
└── venv/
```

## Model
YOLOv8 Nano (`yolov8n.pt`)

## Tracking Algorithm
ByteTrack

## Author
CodeAlpha AI Internship Project
