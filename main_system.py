import cv2
import csv
import sys
from datetime import datetime

# -------- MODE --------
mode = "CLASS"
if len(sys.argv) > 1:
    mode = sys.argv[1].upper()

# -------- IMPORT MODULES --------
from modules.database import mark_attendance_db, create_tables
from modules.voice import speak

from bus_module import check_bus
from hostel_module import check_hostel
from lab_module import mark_lab_entry

# -------- INIT DATABASE --------
create_tables()

# -------- LOAD STUDENTS --------
students = {}
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students[row["id"]] = row

# -------- LABELS --------
labels = {
    0: "Ajay",
    1: "Santhosh"
}

# -------- LOAD FACE MODEL --------
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_model.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# -------- CAMERA --------
cam = cv2.VideoCapture(0)
qr_detector = cv2.QRCodeDetector()

marked_names = []
current_qr_id = None

print(f"🚀 SYSTEM STARTED IN {mode} MODE | Press ESC to exit")

# ================= MAIN LOOP =================
while True:
    ret, frame = cam.read()
    if not ret:
        print("❌ Camera not opening")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # -------- QR SCAN --------
    data, bbox, _ = qr_detector.detectAndDecode(frame)

    if bbox is not None and data:
        current_qr_id = data.strip()

        if current_qr_id in students:
            student = students[current_qr_id]
            cv2.putText(frame, f"{mode}: {student['name']}",
                        (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (255, 0, 0), 2)
        else:
            cv2.putText(frame, "Invalid QR",
                        (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 0, 255), 2)

    # -------- FACE DETECTION --------
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        id, confidence = recognizer.predict(face)

        if confidence < 60:
            name = labels.get(id, "Unknown")

            if current_qr_id and current_qr_id in students:
                student = students[current_qr_id]

                if student["name"] == name:

                    if name not in marked_names:

                        # -------- SAVE ATTENDANCE --------
                        now = datetime.now()
                        date = now.strftime("%Y-%m-%d")
                        time = now.strftime("%H:%M:%S")

                        mark_attendance_db(name, date, time)

                        # -------- MODULE ACTIONS --------
                        if mode == "LAB":
                            mark_lab_entry(current_qr_id, name)

                        elif mode == "BUS":
                            check_bus(current_qr_id)

                        elif mode == "HOSTEL":
                            check_hostel(current_qr_id)

                        # -------- VOICE --------
                        speak(f"Attendance marked for {name}")

                        marked_names.append(name)
                        print(f"✅ Attendance marked for {name}")

                    text = f"{name} VERIFIED ✅"

                else:
                    text = "FACE NOT MATCH ❌"
            else:
                text = "SCAN QR FIRST ❗"
        else:
            text = "Unknown Face ❌"

        # -------- DRAW BOX --------
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(frame, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # -------- ADD TIME (FIXED POSITION) --------
    time_now = datetime.now().strftime("%H:%M:%S")
    cv2.putText(frame, time_now, (10, 450),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (255, 255, 255), 2)
    cv2.putText(frame, f"Mode: {mode}", (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7,
            (0, 255, 255), 2)
    # -------- SHOW WINDOW --------
    cv2.imshow("Smart Campus System", frame)

    # -------- EXIT --------
    if cv2.waitKey(1) == 27:
        break

# -------- CLEANUP --------
cam.release()
cv2.destroyAllWindows()
