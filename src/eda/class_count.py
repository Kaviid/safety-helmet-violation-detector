from pathlib import Path
import xml.etree.ElementTree as ET
import os

# Counting 'Dataset-3' Dataset
print("'Dataset-3' Dataset --------------------------------\n")

classes = {}
total_labels = 0
blank_label_file = 0
total_boxes = 0
total_imgs = 0

for f in Path("data/raw/Dataset-3/images").rglob("*.jpg"):
    total_imgs += 1

for f in Path("data/raw/Dataset-3/labels").rglob("*.txt"):
    if os.path.getsize(f) == 0:
        blank_label_file += 1
        continue

    total_labels += 1
    text = f.read_text()

    for line in text.splitlines():
        if not line.strip():
            continue
        total_boxes += 1
        id = int(line.split()[0])
        if id not in classes:
            classes[id] = 1
        else :
            classes[id] += 1

print(f"Total images : {total_imgs}")
print(f"Label files  : {total_labels}")    
print(f"Empty files : {blank_label_file}")     
print(f"Total boxes : {total_boxes}")

for class_id, count in sorted(classes.items()):
    print(f"{class_id} : {count}")