import numpy as np
from pathlib import Path
import xml.etree.ElementTree as ET
import cv2

#========================================================================================
print("Starting Dataset-3 analize")

total_boxes = 0
problems = []
tiny_boxes_5 = [] # For count tiny boxes size and store that file
tiny_boxes_8 = []
area_list = []

for f in Path("data/raw/Dataset-3/labels").rglob("*.txt"): 
    text = f.read_text()
    for line in text.splitlines():
        total_boxes += 1
        id = line.split()[0]
        x_center = float(line.split()[1])
        y_center = float(line.split()[2])
        box_width = float(line.split()[3])
        box_height = float(line.split()[4])

        img_path = f.parent.parent / "images" / (f.stem + ".jpg")
        #print(str(img_path))
        m = cv2.imread(str(img_path))
        img_h,img_w = m.shape[:2]
        #print(img_h, img_w)

        xmin = (x_center - box_width / 2)  * img_w
        xmax = (x_center + box_width / 2) * img_w
        ymin = (y_center - box_height / 2) * img_h
        ymax = (y_center + box_height / 2) * img_h

        box_w = xmax - xmin
        box_h = ymax - ymin
        area = box_w * box_h

        area_list.append((f.name , area))

        if box_w < 5 or box_h < 5:
            tiny_boxes_5.append(f.name)
        if box_w < 8 or box_h < 8:
            tiny_boxes_8.append(f.name)

        def add_problems(reason):
            problems.append((f.name, id, xmin, ymin, xmax, ymax, reason))

        if xmin == xmax or ymin == ymax :
            add_problems("0 pixels wide")
            continue
        if xmin > xmax :
            add_problems("bad width")
            continue
        if ymin > ymax :
            add_problems("bad height")
            continue
        if xmin < 0 or ymin < 0 :
            add_problems("starts outside the image")
            continue
        if xmax > img_w or ymax > img_h :
            add_problems("ends outside the image")
            continue

print(f"{len(problems)}\n")
#for i in problems: #Use test file in my pc > document
#    print(i)

print("Box sizes analyzing...")

#print(f"{len(area_list)}") #Must equal to 120279 (From class_count.py value)

#for i in area_list[:10]: #For sample show of list
#    print(f"{i[0]} : {i[1]}")

print("IQR outliers on area analyzing...\n")

nums = []
for i in area_list:
    nums.append(i[1])

q1 = np.percentile(nums, 25) # %25
q3 = np.percentile(nums, 75) # %75

#Results....

print(f"Total boxes checked : {len(area_list)}")
print(f"Broken boxes : {len(problems)}")
print(f"Min area : {min(area_list, key=lambda p: p[1])}")
print(f"Max area : {max(area_list, key=lambda p: p[1])}")

total = 0
for i in area_list:
    total += i[1]
print(f"Avg : {total/len(area_list)}")
print(f"Area q1 : {q1}")
print(f"Area q3 : {q3}")

iqr = q3 - q1
lower_f = q1 - 1.5 * iqr
higher_f = q3 + 1.5 * iqr

print(f"IQR : {iqr}")
print(f"Lower fence : {lower_f}")
print(f"Upper fence : {higher_f}")

outliers = []
for i in area_list:
    if i[1] < lower_f:
        outliers.append((i[0], i[1], "small outlier"))
        continue
    if i[1] > higher_f:
        outliers.append((i[0], i[1], "big outlier"))

outliers.sort(key=lambda p: p[1], reverse=True) #Sort the pairs by area biggest ones come to first
print(f"\nTop 5 biggest outliers : {outliers[:5]}")

outliers.sort(key=lambda p: p[1]) #Sort again smallest one come to first
print(f"\nTop 5 smallest outliers : {outliers[:5]}")

print(f"\nTiny boxes < 5 : {len(tiny_boxes_5)}")
print(f"Tiny boxes < 8 : {len(tiny_boxes_8)}")


#I got 5 biggest and 5 smallest area so we must find are those what? 
#So let's again visualize these...

Path("outputs/eda/Dataset-3_outliers").mkdir(parents=True, exist_ok=True)

dataset_3_files = []

for f in Path("data/raw/Dataset-3/labels").rglob("*.txt"):
    dataset_3_files.append(f)

#Got file names from top 5 biggest and smallest area...
ten_files = ["data/raw/Dataset-3/labels/part2_000286_jpg.rf.124620ab8b69ff0879a17da9d8d10011.txt",
             "data/raw/Dataset-3/labels/000390_jpg.rf.4a3f4de8a5524e65dd4c6acf96fc5a0e.txt", 
             "data/raw/Dataset-3/labels/part2_001074_jpg.rf.ff3b52621fd0f7edfdf4f4487bdc458f.txt" ,
             "data/raw/Dataset-3/labels/001008_jpg.rf.0eb41fa87f5ce35060f19b2f1322a0c3.txt", 
             "data/raw/Dataset-3/labels/001199_jpg.rf.bcc59dedbd40b3fafbd8ce8fdb26b621.txt",

             "data/raw/Dataset-3/labels/PartB_00123_jpg.rf.c0b25853bb4122885519182f087cabd4.txt",
             "data/raw/Dataset-3/labels/PartB_02090_jpg.rf.090d843c443e31cbdd160f7323109752.txt",
             "data/raw/Dataset-3/labels/000404_jpg.rf.9307d43d9fe1e07e3705623d1cf44f6d.txt",
             "data/raw/Dataset-3/labels/PartB_02286_jpg.rf.0f1e71b8a2c489e68beb0780f065d721.txt",
             "data/raw/Dataset-3/labels/000682_jpg.rf.b3eb95b916adad7280f24d790315f9ef.txt"]

colours = {
    0: (0, 255, 0),      # green
    1:   (0, 0, 255),      # red
}

for txt_path in ten_files:

    img_name = Path(txt_path).stem + ".jpg"
    img_path = Path("data/raw/Dataset-3/images") / img_name
    img = cv2.imread(str(img_path))
    if img is None:
        print("Image not found:", img_path)
        continue

    h, w = img.shape[:2]

    for line in Path(txt_path).read_text().splitlines():
        if not line.strip():
            continue
        #print(line)
        parts = line.split()
        #print(parts)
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

        colour = colours[int(class_id)]

        cv2.rectangle(img, (x1, y1), (x2, y2), colour, 2)
        cv2.putText(img, class_id, (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, colour, 2)
        
    cv2.imwrite(str(Path("outputs/eda/Dataset-3_outliers") / img_name), img)

print("\nDataset-3 outlier box draw done")
