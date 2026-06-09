import cv2
import csv

# Load student data
students = {}

with open("students.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students[row["id"]] = row

# Start camera
cam = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

print("QR Entry Gate Started... Press ESC to exit")

while True:
    ret, frame = cam.read()

    if not ret:
        break

    data, bbox, _ = detector.detectAndDecode(frame)

    if bbox is not None and data:
        student_id = data.strip()

        if student_id in students:
            student = students[student_id]

            text = student["name"] + " - " + student["department"]

            print("QR Detected:", student_id, student["name"])

        else:
            text = "Invalid QR Code"
            print("Invalid QR")

        # Show text on screen
        cv2.putText(frame, text, (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

    cv2.imshow("QR Entry Gate", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()