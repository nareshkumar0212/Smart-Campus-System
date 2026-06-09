import csv
from datetime import datetime

def mark_attendance(name):

    student_id = ""
    department = ""

    with open("students.csv","r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["name"] == name:
                student_id = row["id"]
                department = row["department"]

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open("attendance.csv","a",newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student_id,name,department,date,time])

    print("Attendance marked for", name)