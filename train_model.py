import os
import cv2
import numpy as np

dataset_path = "dataset"

faces = []
labels = []

label_map = {}   # optional but useful
current_label = 0

for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_map[current_label] = person_name

    for image_name in os.listdir(person_path):
        image_path = os.path.join(person_path, image_name)

        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        # ✅ FIX: check image loaded
        if img is None:
            print("❌ Skipping invalid image:", image_path)
            continue

        faces.append(img)
        labels.append(current_label)

    current_label += 1

# ❗ EXTRA SAFETY CHECK
if len(faces) == 0:
    print("❌ No images found. Check dataset folder.")
    exit()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))

recognizer.save("face_model.yml")

print("✅ Face model trained successfully!")
print("Label Map:", label_map)