import tkinter as tk
from tkinter import messagebox
import csv

# -------- SEARCH STUDENT --------
def search_student():
    student_id = entry_id.get()

    found = False

    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["id"] == student_id:

                entry_name.delete(0, tk.END)
                entry_name.insert(0, row["name"])

                entry_dept.delete(0, tk.END)
                entry_dept.insert(0, row["department"])

                found = True
                show_extra_details(student_id)
                break

    if not found:
        messagebox.showerror("Error", "Student not found")


# -------- SHOW EXTRA MODULE DATA --------
def show_extra_details(student_id):
    # Hostel
    try:
        with open("hostel.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["id"] == student_id:
                    hostel_label.config(text=f"Hostel: Room {row['room_no']} Block {row['block']}")
                    break
    except:
        hostel_label.config(text="Hostel: No Data")

    # Bus
    try:
        with open("bus.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["id"] == student_id:
                    bus_label.config(text=f"Bus: {row['bus_no']} ({row['route']})")
                    break
    except:
        bus_label.config(text="Bus: No Data")

    # Attendance Count
    try:
        count = 0
        with open("attendance.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["id"] == student_id:
                    count += 1
        attendance_label.config(text=f"Attendance Records: {count}")
    except:
        attendance_label.config(text="Attendance: No Data")


# -------- UPDATE STUDENT --------
def update_student():
    student_id = entry_id.get()
    new_name = entry_name.get()
    new_dept = entry_dept.get()

    rows = []

    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["id"] == student_id:
                row["name"] = new_name
                row["department"] = new_dept
            rows.append(row)

    with open("students.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","name","department"])
        writer.writeheader()
        writer.writerows(rows)

    messagebox.showinfo("Success", "Student updated successfully")


# -------- GUI --------
root = tk.Tk()
root.title("Teacher Panel")
root.geometry("400x500")

tk.Label(root, text="Teacher Panel", font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Button(root, text="Search", command=search_student).pack(pady=5)

tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Department").pack()
entry_dept = tk.Entry(root)
entry_dept.pack()

tk.Button(root, text="Update Student", command=update_student).pack(pady=10)

# Extra details
hostel_label = tk.Label(root, text="Hostel: ")
hostel_label.pack()

bus_label = tk.Label(root, text="Bus: ")
bus_label.pack()

attendance_label = tk.Label(root, text="Attendance: ")
attendance_label.pack()

root.mainloop()