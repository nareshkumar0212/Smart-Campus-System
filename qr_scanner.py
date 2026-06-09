import cv2
import csv
from datetime import datetime
import winsound

# Load face cascadeface_cascade = cv2
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Load student data into dictionary
students = {}

with open("students.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students[row["id"]] = row

# Start Camera
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
detector = cv2.QRCodeDetector()

print("Smart Attendance System Started... Press ESC to exit")

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Convert to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # Draw rectangle around detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # QR Detection
    data, bbox, _ = detector.detectAndDecode(frame)

    if bbox is not None and data:
        student_id = data.strip()

        if student_id in students:

            # Face must be present
            if len(faces) > 0:

                student = students[student_id]

                now = datetime.now()
                date = now.strftime("%Y-%m-%d")
                time = now.strftime("%H:%M:%S")

                # Check duplicate attendance
                already_marked = False

                try:
                    with open("attendance.csv", mode="r") as file:
                        reader = csv.reader(file)
                        for row in reader:
                            if row[0] == student_id and row[3] == date:
                                already_marked = True
                                break
                except FileNotFoundError:
                    pass

                if not already_marked:
                    with open("attendance.csv", mode="a", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow([student_id, student['name'], student['department'], date, time])

                    winsound.Beep(1000, 300)

                    text = f"{student['name']} - Attendance Saved"
                    print(f"Attendance Saved for {student['name']}")

                else:
                    text = f"{student['name']} - Already Marked Today"
                    print(f"{student['name']} already marked today")

            else:
                text = "Face Not Detected!"
                print("Face not detected")

        else:
            text = "Student Not Found"

        cv2.putText(frame, text, (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()