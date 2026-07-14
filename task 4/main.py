"""
Main entry point for the Object Detection and Tracking application.
"""

import argparse
import sys
import cv2
import datetime
from pathlib import Path
from collections import defaultdict

from config.settings import Settings
from utils.logger import setup_logger
from utils.fps import FPSCounter
from utils.csv_logger import CSVLogger
from utils.video import VideoHandler, VideoRecorder
from utils.drawing import Drawer
from detector.detector import Detector
from tracker.tracker import Tracker

def parse_args():
    parser = argparse.ArgumentParser(
        description="Real-time Object Detection and Tracking"
    )

    parser.add_argument(
        "--source",
        type=str,
        default="0",
        help="Video source (0 for webcam or path to video)"
    )

    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="YOLO model (e.g. yolov8n.pt, yolov8m.pt, yolov8l.pt)"
    )

    parser.add_argument(
        "--tracker",
        type=str,
        default=None,
        choices=["bytetrack", "botsort"],
        help="Tracking algorithm"
    )

    parser.add_argument(
        "--conf",
        type=float,
        default=None,
        help="Confidence threshold"
    )

    parser.add_argument(
        "--iou",
        type=float,
        default=None,
        help="NMS IoU threshold"
    )

    parser.add_argument(
        "--imgsz",
        type=int,
        default=None,
        help="Inference image size (640, 960, 1280...)"
    )

    parser.add_argument(
        "--device",
        type=str,
        default=None,
        help="Device (auto, cpu, cuda, 0)"
    )

    parser.add_argument(
        "--classes",
        nargs="+",
        type=int,
        default=None,
        help="Filter by class IDs (e.g. 0 2)"
    )

    parser.add_argument(
        "--save",
        action="store_true",
        help="Save processed video"
    )

    parser.add_argument(
        "--show-fps",
        action="store_true",
        help="Display FPS"
    )

    parser.add_argument(
        "--show-time",
        action="store_true",
        help="Display timestamp"
    )

    return parser.parse_args()

def main():
    args = parse_args()
    
    # Ensure all required output directories exist
    Path("output").mkdir(exist_ok=True)
    Path("models").mkdir(exist_ok=True)
    
    # Initialize Logger
    logger = setup_logger()
    logger.info("Starting Object Tracking Application")
    
    # Load configuration, override with CLI args if provided
    settings = Settings()
    
    model_name = args.model if args.model else settings.model.name

    conf = (
        args.conf
        if args.conf is not None
        else settings.model.confidence
        )

    iou = (
        args.iou
        if args.iou is not None
        else settings.model.iou
    )

    imgsz = (
        args.imgsz
        if args.imgsz is not None
        else settings.model.imgsz
    )

    device = (
        args.device
        if args.device is not None
        else settings.model.device
    )

    tracker_type = (
        args.tracker
        if args.tracker
        else settings.tracker.type
    )

    classes = (
        args.classes
        if args.classes is not None
        else settings.model.classes
    )

    save_output = args.save or settings.output.save_video
    
    # Update visualization settings based on args
    if args.show_fps:
        settings.viz.show_fps = True
    if args.show_time:
        settings.viz.show_timestamp = True
        
    logger.info(f"Source: {args.source}")
    logger.info(f"Model: {model_name}, Tracker: {tracker_type}")
    
    try:
        # Initialize components
        video_handler = VideoHandler(args.source)
        detector = Detector(
        model_name=model_name,
        confidence=conf,
        iou=iou,
        imgsz=imgsz,
        device=device,
        classes=classes,
        )

        tracker = Tracker(tracker_type=tracker_type)
        drawer = Drawer(config=settings.viz)
        fps_counter = FPSCounter()
        csv_logger = CSVLogger()
        
        width, height = video_handler.get_resolution()
        fps = video_handler.fps
        logger.info(f"Video Resolution: {width}x{height} @ {fps} FPS")
        
        recorder = None
        if save_output:
            out_filename = f"output_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            recorder = VideoRecorder(output_dir="output", filename=out_filename, fps=fps, width=width, height=height)
            logger.info(f"Recording output to output/{out_filename}")
            
        model_info = f"{model_name.replace('.pt', '')} + {tracker_type}"
        
        logger.info("Starting processing loop. Press 'q' to quit.")
        
        frame_count = 0
        while True:
            ret, frame = video_handler.read_frame()
            if not ret:
                logger.info("End of video stream or failed to grab frame.")
                break
                
            frame_count += 1
            
            # Detect and Track
            detections = tracker.track(frame, detector)
            
            # Prepare data for CSV logging
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
            csv_data = []
            class_counts = defaultdict(int)
            
            for det in detections:
                det['Frame'] = frame_count
                det['Timestamp'] = timestamp
                csv_data.append(det)
                class_counts[det['Class']] += 1
                
            # Log to CSV
            if csv_data:
                csv_logger.save(csv_data)
                
            # Draw visualizations
            frame = drawer.draw_detections(frame, detections)
            
            current_fps = fps_counter.update()
            frame = drawer.draw_stats(frame, current_fps, dict(class_counts), (width, height), model_info)
            
            # Display
            cv2.imshow("Object Tracking", frame)
            
            # Record
            if recorder:
                recorder.write(frame)
                
            # Handle user input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                logger.info("User requested termination. Quitting...")
                break
                
    except Exception as e:
        logger.error(f"An error occurred: {e}", exc_info=True)
        
    finally:
        logger.info("Cleaning up resources...")
        if 'video_handler' in locals():
            video_handler.release()
        if 'recorder' in locals() and recorder is not None:
            recorder.release()
        cv2.destroyAllWindows()
        logger.info("Application exited cleanly.")

if __name__ == "__main__":
    main()
