from ultralytics import YOLO
from pathlib import Path

MODELS = {"yolo26x": "runs/yolo26x_640/weights/best.pt"}



def main():
    for model_name, weights in MODELS.items():
        print(f"\nTesting {model_name} ...")

        model = YOLO(weights) # load that trained model in runs folder
        model.val(data="configs/Dataset-3_v1.yaml",
                  split="test",               # use the 500 test images, not val
                  imgsz=640,
                  batch=16,
                  conf=0.15,
                  device=0,
                  project=str(Path.cwd() / "runs"),
                  name=f"test_{model_name}_3")  # ex - runs/test_yolo26n

    print("\nTesting finished!")
    
if __name__ == "__main__":
    main()
 