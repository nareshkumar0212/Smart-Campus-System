import csv
from datetime import datetime

def mark_lab_entry(student_id, name):

    now = datetime.now()
    time_in = now.strftime("%H:%M:%S")

    with open("lab.csv","a",newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student_id, name, "AI Lab", time_in, ""])

    print("Lab entry marked for", name)