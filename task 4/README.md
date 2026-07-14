# Real-Time Multi-Object Tracking & Detection System

This project is a modular, production-ready computer vision application designed to perform high-fidelity object detection and multi-object tracking. Powered by Ultralytics YOLOv8 and advanced tracking algorithms (BoT-SORT and ByteTrack), it handles live streams, video files, and webcam feeds.

## Overview
The application detects target items, labels them with unique IDs, logs bounding box parameters and track events to a CSV file in real-time, and can optionally record the annotated output feed.

## Features
*   **Deep Learning Detection**: Integrates YOLOv8 (supporting Nano, Medium, Large, and X-Large weights) for precise multi-class classification and detection.
*   **State-of-the-Art Tracking**: Implements ByteTrack and BoT-SORT for persistent ID assignment even through partial occlusions and crowded environments.
*   **Automatic Model Downloads**: On execution, missing pre-trained weight files (`.pt`) are automatically downloaded from Ultralytics assets or can be pre-fetched manually.
*   **Real-time HUD/overlay**: Displays live HUD elements: current FPS, frame resolution, timestamp, detection parameters (model & device type), and individual object tallies.
*   **CSV Event Logging**: Saves frame index, track ID, bounding box coordinate arrays (`[X1, Y1, X2, Y2]`), class name, confidence, and timestamp.
*   **Video Recording**: Encodes the annotated footage to `output/` using standard MP4 compression.

## Tech Stack
*   **Language**: Python 3.8+
*   **Computer Vision**: OpenCV, Ultralytics YOLOv8, PyYAML, NumPy
*   **System utilities**: colorlog, PyYAML

## Folder Structure
```
task 4/
├── config/
│   ├── config.yaml        # Main settings file (model name, thresholds, overlays)
│   └── settings.py        # Config parser loading YAML settings
├── detector/
│   └── detector.py        # YOLOv8 inference and detection parser wrapper
├── tracker/
│   └── tracker.py         # ByteTrack/BoT-SORT tracker configuration wrapper
├── utils/
│   ├── csv_logger.py      # Exports tracking data to CSV
│   ├── drawing.py         # Renders bounding boxes, statistics HUD overlay
│   ├── fps.py             # Computes sliding window running FPS
│   ├── logger.py          # Setup console & file logging
│   └── video.py           # Handles OpenCV VideoCapture/VideoWriter streams
├── .gitignore             # Git exclusion rules
├── download_models.py     # Script to pre-download YOLOv8 weights files
├── LICENSE                # MIT License
├── main.py                # Main entry point coordinating loop execution
├── README.md              # Detailed documentation
└── requirements.txt       # Project dependencies
```

## Installation

### Prerequisites
*   Python 3.8 or higher.
*   A CUDA-capable GPU is highly recommended for real-time tracking performance (e.g., yolov8l.pt), but the code automatically falls back to CPU if CUDA is unavailable.

### Steps
1.  Navigate to the project root:
    ```bash
    cd "task 4"
    ```
2.  Create a virtual environment:
    ```bash
    python -m venv venv
    ```
3.  Activate the virtual environment:
    *   **Windows (PowerShell)**:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    *   **macOS / Linux**:
        ```bash
        source venv/bin/activate
        ```
4.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Downloading Pre-trained Models
You can run the main script directly, and the YOLO library will automatically download the requested model. Alternatively, you can use the pre-download helper script:
```bash
python download_models.py yolov8l.pt
```

## How to Run

### Command Line Options
You can customize the detection and tracking parameters directly via the CLI:
*   `--source`: Video source. Defaults to `"0"` (webcam). Can be a file path to an `.mp4`/`.avi` file.
*   `--model`: Name of the weights file (e.g. `yolov8n.pt`, `yolov8m.pt`, `yolov8l.pt`).
*   `--tracker`: Choice of tracker (`bytetrack` or `botsort`).
*   `--conf`: Confidence threshold.
*   `--iou`: Intersection-over-Union (IoU) threshold for NMS.
*   `--imgsz`: Target inference resolution.
*   `--device`: Device choice (`auto`, `cpu`, `cuda`, or `0`).
*   `--classes`: Filter by class IDs (e.g., `0` for person, `2` for car).
*   `--save`: Saves the output video.
*   `--show-fps`: Show FPS count on screen.
*   `--show-time`: Show timestamp overlay on screen.

### Examples

**Run on webcam using YOLOv8-Nano (highly optimized for CPU):**
```bash
python main.py --source 0 --model yolov8n.pt --tracker bytetrack
```

**Run on a video file using YOLOv8-Large on GPU and save output:**
```bash
python main.py --source "path/to/video.mp4" --model yolov8l.pt --device cuda --save
```

## Outputs
*   **CSV Log**: Saved to `output/detections.csv`.
*   **Video Recording**: Saved to `output/output_YYYYMMDD_HHMMSS.mp4`.

## Future Improvements
*   Add customizable tracking region of interest (ROI) via GUI.
*   Add direction movement vectors and velocity calculations for tracked targets.
*   Add multi-camera tracking integration.

## License
Distributed under the MIT License. See `LICENSE` for details.

## Author
CodeAlpha Intern
