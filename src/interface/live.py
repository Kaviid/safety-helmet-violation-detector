from ultralytics import YOLO
from pathlib import Path
import sys
import cv2
import time

MODEL_PATH = "models/helmet_v1_yolo26s.pt"
CONF = 0.20 #Read docs/model_evaluate.md for why choose 0.20

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 2:
        print("Usage: python src/inference/live.py <0 for webcam | video path>")
        sys.exit(1)

    source = sys.argv[1]
    if source.isdigit() :
        source = int(source)

    if not Path(source).exists():
        print(f"Video not found : {source}")
        sys.exit(1)

    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Could not open the camera or video")
        sys.exit(1)

    while True:
        ok,frame = cap.read() #read one frame and Ok store True or False - False mean end of video
        if not ok:
            break

        results = model.predict(frame, 
                               conf=CONF, 
                               verbose=True) #check one frame and predict

        result = results[0]
        draw = result.plot() #Give copy of frame with box
        