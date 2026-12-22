
from pathlib import Path
from ultralytics import YOLO

# Load trained model
model_path = Path(
    r"C:\Users\admin\Desktop\pcb defect detection system\runs\detect\runs\pcb_defect\first_training\weights\best.pt"
)

model = YOLO(str(model_path))

# Enter the path of a PCB image
image_path = input("Enter PCB image path: ").strip().strip('"')

# Check whether image exists
if not Path(image_path).exists():
    print("Image not found! Check the image path.")
else:
    # Detect PCB defects
    results = model.predict(
        source=image_path,
        conf=0.25,
        save=True
    )

    # Display detected defects
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            defect_name = model.names[class_id]

            print(
                f"Defect: {defect_name} | "
                f"Confidence: {confidence:.2%}"
            )

    print("\nDetection completed!")
    print("Output saved inside the runs/detect folder.")
