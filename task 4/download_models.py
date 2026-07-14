"""
Script to download YOLOv8 pre-trained weights from Ultralytics.
"""

import sys
import urllib.request
from pathlib import Path

# URLs for different YOLOv8 model weights
MODELS = {
    "yolov8n.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n.pt",
    "yolov8s.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8s.pt",
    "yolov8m.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8m.pt",
    "yolov8l.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8l.pt",
    "yolov8x.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8x.pt",
}

def download_weights(model_name: str) -> None:
    if model_name not in MODELS:
        print(f"Error: Model '{model_name}' is not in the supported list.")
        print(f"Available options: {list(MODELS.keys())}")
        sys.exit(1)
        
    url = MODELS[model_name]
    output_path = Path(model_name)
    
    if output_path.exists():
        print(f"Info: '{model_name}' already exists. Skipping download.")
        return
        
    print(f"Downloading {model_name} from {url}...")
    try:
        # Define block size and progress reporter
        def progress_callback(block_num, block_size, total_size):
            downloaded = block_num * block_size
            percent = min(100.0, (downloaded / total_size) * 100.0) if total_size > 0 else 0
            sys.stdout.write(f"\rProgress: {percent:.1f}% ({downloaded / (1024*1024):.2f} MB of {total_size / (1024*1024):.2f} MB)")
            sys.stdout.flush()
            
        urllib.request.urlretrieve(url, str(output_path), reporthook=progress_callback)
        print(f"\nSuccess: Downloaded {model_name} successfully.")
    except Exception as e:
        print(f"\nError downloading {model_name}: {e}")
        if output_path.exists():
            output_path.unlink() # Clean up partial downloads
        sys.exit(1)

if __name__ == "__main__":
    # Default to downloading yolov8l.pt (used in default configuration)
    selected_model = "yolov8l.pt"
    if len(sys.argv) > 1:
        selected_model = sys.argv[1]
        
    download_weights(selected_model)
