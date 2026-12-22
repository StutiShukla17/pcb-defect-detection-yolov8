# pcb-defect-detection-yolov8
AI-based PCB defect detection and visual inspection using YOLOv8, Python and OpenCV.
# AI-Based PCB Defect Detection and Visual Inspection System

## Project Overview
This project focuses on detecting and localizing defects on Printed Circuit Boards (PCBs) using computer vision and deep learning. It uses the YOLOv8 object detection model to identify defects from PCB images.

## Objectives
- Automate PCB visual inspection using AI.
- Detect and localize PCB defects in images.
- Display predicted defect classes and confidence scores.
- Explore the use of computer vision in electronics quality inspection.

## Technologies Used
- Python
- YOLOv8
- OpenCV
- PyTorch
- ONNX

## Project Workflow
1. Collect and prepare PCB defect image data.
2. Organize and annotate the dataset.
3. Train the YOLOv8 object detection model.
4. Evaluate the model using precision, recall and mean Average Precision (mAP).
5. Use the trained model to predict defects in PCB images.

## Model Evaluation
The initial model evaluation produced the following results:

| Metric | Score |
|---|---:|
| Precision | 0.703 |
| Recall | 0.499 |
| mAP@50 | 0.543 |
| mAP@50–95 | 0.215 |

These results represent the initial training and evaluation stage. Further improvements are required.

## Current Status
- YOLOv8 model trained and evaluated.
- Model exported to ONNX format.
- Further improvements and deployment exploration are ongoing.

## Learning Outcomes
- Understanding object detection using YOLOv8.
- Working with image datasets and annotations.
- Applying OpenCV and Python to visual inspection.
- Understanding model evaluation metrics.

## Prediction Result

The YOLOv8 model detects missing-hole defects
and highlights their locations using bounding boxes
with confidence scores.

![PCB Missing Hole Detection](results/pcb_missing_hole_prediction.jpg)
