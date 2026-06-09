import cv2
import numpy as np
from attendance import mark_attendance

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_model.yml")

# Labels
labels = {
    0: "Ajay"
}

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

cam = cv2.VideoCapture(0)

# Prevent duplicate entries
marked_names = []

print("Face Recognition Started... Press ESC to exit")

while True:
    ret, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]

        id, confidence = recognizer.predict(face)

        if confidence < 60:
            name = labels.get(id, "Ajay")

            print("Face Recognized:", name)

            # ✅ Only mark once
            if name not in marked_names:
                mark_attendance(name)
                marked_names.append(name)

        else:
            name = "Unknown"

        # Draw box
        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

        # ✅ FIXED PRINT TEXT LINE
        text = name + " (" + str(round(confidence,2)) + ")"

        cv2.putText(frame, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0,255,0), 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()