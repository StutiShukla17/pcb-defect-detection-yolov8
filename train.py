
from pathlib import Path
from ultralytics import YOLO

# Exact location of the dataset configuration
DATA_YAML = Path(
    r"C:\Users\admin\Downloads\PCB Dataset Defect.v1-initital-ver.yolov8\data.yaml"
)

# Check whether the file exists
if not DATA_YAML.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_YAML}")

print("Dataset configuration found!")

# Load a pretrained YOLOv8 Nano model
model = YOLO("yolov8n.pt")
#Start training
model.train(
    data=str(DATA_YAML),
    epochs=30,
    imgsz=640,
    batch=8,
    project="runs/pcb_defect",
    name="first_training"
)

