import cv2
from ultralytics import YOLO

# Using a more robust model for a major project
model = YOLO('yolov8n.pt') 

def detect_hazards(frame):
    results = model(frame)
    annotated_frame = results[0].plot()
    
    # Logic: Count people and check for safety
    detections = results[0].boxes.cls.cpu().numpy()
    people_count = len([x for x in detections if x == 0]) # 0 is 'person' in COCO
    
    return annotated_frame, people_count