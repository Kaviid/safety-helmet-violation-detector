from pathlib import Path
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import cv2


print("'Dataset-3' dataset size analyzing...\n")

sizes = {}
boxes_per_img = []

for f in Path("data/raw/Dataset-3/labels").rglob("*.txt"):
    img_path = f.parent.parent / "images" / (f.stem + ".jpg")
    m = cv2.imread(str(img_path))
    height,width = m.shape[:2]
    #print(width * height)

    key = f"{width}x{height}"
    if key in sizes:
        sizes[key] += 1
    else : 
        sizes[key] = 1

    count = 0
    text = f.read_text().splitlines()
    for line in text:
        id = int(line.split()[0])
        if id == 0:
            count += 1
    #print(count)
    boxes_per_img.append(count)
    
print("\nImages sizes : ")
for key, value in sizes.items():
    print(f"{key} : {value}")

#print(boxes_per_img)
print("\nBoxes per image analyzing...")
print(f"Min : {min(boxes_per_img)}")
print(f"Max : {max(boxes_per_img)}")
print(f"Avg : {sum(boxes_per_img)/len(boxes_per_img)}")

plt.hist(boxes_per_img, bins=20)# bars show how often each value appears...
plt.xlabel("Boxes per image")
plt.ylabel("Number of images")
plt.title("My title")
plt.savefig("outputs/eda/boxes_per_image-Dataset-3.png")