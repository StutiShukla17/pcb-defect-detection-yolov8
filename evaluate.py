
from pathlib import Path
from ultralytics import YOLO

# Load trained model
model_path = Path(
    r"C:\Users\admin\Desktop\pcb defect detection system\runs\detect\runs\pcb_defect\first_training\weights\best.pt"
)

# Dataset configuration
data_yaml = Path(
    r"C:\Users\admin\Downloads\PCB Dataset Defect.v1-initital-ver.yolov8\data.yaml"
)

model = YOLO(str(model_path))

# Evaluate on the test dataset
metrics = model.val(
    data=str(data_yaml),
    split="test",
    device="cpu",
    imgsz=416
)

print("Test evaluation completed!")
print("Precision:", metrics.box.mp)
print("Recall:", metrics.box.mr)
print("mAP50:", metrics.box.map50)
print("mAP50-95:", metrics.box.map)

metrics = model.val(
    data=str(data_yaml),
    split="test",
    device="cpu",
    imgsz=416,
    plots=True
)