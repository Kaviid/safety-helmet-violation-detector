from ultralytics import YOLO
from pathlib import Path
import sys
import cv2
import time
import math
from datetime import datetime, timezone

MODEL_PATH = "models/helmet_v1_yolo26s.pt"
CONF = 0.20 #Read docs/model_evaluate.md for why choose 0.20

now = datetime.now()

Path("outputs/violations").mkdir(parents=True, exist_ok=True) #Folder create to save violations

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 2:
        print("Usage: python src/interface/live.py <0 for webcam | video path>")
        sys.exit(1)

    source = sys.argv[1]
    if source.isdigit() :
        source = int(source)
    elif not Path(source).exists():
        print(f"Video not found : {source}")
        sys.exit(1)

    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Could not open the camera or video")
        sys.exit(1)

    video_fps = cap.get(cv2.CAP_PROP_FPS) or 30 #the video's real speed 
    delay = int(1000 / video_fps) #if vid has 30 frames per second, one frame take atleast 1,000 ÷ 30 = 33 ms


    while True:
        ok,frame = cap.read() #read one frame and Ok store True or False - False mean end of video
        if not ok:
            break

        start = time.time()
        results = model.predict(frame, 
                               conf=CONF, 
                               verbose=True) #check one frame and predict
        fps = 1 / (time.time() - start)

        result = results[0]
        draw = result.plot() #Give copy of frame with box

        #Count each class in one frame
        helmet = 0
        no_helmet = 0
        for cl in result:
            if int(cl.boxes.cls.tolist()[0]) == 0:
                helmet += 1
            else:
                
                no_helmet += 1
                xyxy = cl.boxes.xyxy #Get no helmet person box measurements of xyxy
                for box in xyxy:
                    x1 = int(math.ceil(box[0]))
                    y1 = int(math.ceil(box[1]))
                    x2 = int(math.ceil(box[2]))
                    y2 = int(math.ceil(box[3]))

                    crop = frame[y1:y2, x1:x2]  #Crop that person 
                    cv2.imwrite(f"outputs/violations/{now.strftime("%Y-%m-%d-%I-%M-%S-%p")}.jpg", crop)

        #Display information
        if no_helmet > 0:
            box_colour = (0, 0, 150)      # dark red (BGR)
            box_height = 115              # taller, to fit the warning line
        else:
            box_colour = (40, 40, 40)     # dark grey
            box_height = 75

        overlay = draw.copy()
        cv2.rectangle(overlay, (0, 0), (400, box_height), box_colour, -1)
        draw = cv2.addWeighted(overlay, 0.6, draw, 0.4, 0)

        # text on top of the box
        cv2.putText(draw, f"FPS: {fps:.0f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(draw, f"Helmet: {helmet}  No helmet: {no_helmet}", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        if no_helmet > 0:
            cv2.putText(draw, "WARNING: NO HELMET!", (10, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 3)   # yellow, stands out on red

        cv2.imshow("Safety helmet detector (Press q for exit)",draw)
        if cv2.waitKey(delay) &  0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()