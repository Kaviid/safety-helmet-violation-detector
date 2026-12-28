from pathlib import Path
import xml.etree.ElementTree as ET
import random
import cv2

# make output folders (exist_ok=True : means no error if they already exist. because sometime can file doesn't exist.)
Path("outputs/eda/dataset-3").mkdir(parents=True, exist_ok=True)

# 'Dataset-3' dataset -------------------------------------

dtset_3 = []

for f in Path("data/raw/Dataset-3/labels").rglob("*.txt"):
    dtset_3.append(f) # we store full path

ten_files = random.sample(dtset_3, 10)

for label_path in ten_files:
    # find the matching image: .../annotations/x.txt -> .../images/x.jpg
    img_path = label_path.parent.parent / "images" / (label_path.stem + ".jpg")

    img = cv2.imread(str(img_path))
    if img is None:
        print("Image not found:", img_path)
        continue

    h, w = img.shape[:2]

    for line in label_path.read_text().splitlines():
        if not line.strip():
            continue

        parts = line.split()
        class_id = parts[0]
        xc = float(parts[1])
        yc = float(parts[2])
        bw = float(parts[3])
        bh = float(parts[4])

        # YOLO (0-1, centre) -> pixel corners
        x1 = int((xc - bw / 2) * w)
        y1 = int((yc - bh / 2) * h)
        x2 = int((xc + bw / 2) * w)
        y2 = int((yc + bh / 2) * h)

        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, class_id, (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imwrite(str(Path("outputs/eda/dataset-3") / img_path.name), img)

print("Top-view done")