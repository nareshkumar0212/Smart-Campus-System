import tkinter as tk
from tkinter import filedialog, messagebox
import csv
import os
import shutil
import subprocess
import qrcode

image_path = ""

# ---------------- SELECT IMAGE ----------------
def select_image():
    global image_path
    image_path = filedialog.askopenfilename()

    if image_path:
        label_img.config(text=os.path.basename(image_path))


# ---------------- GENERATE QR ----------------
def generate_qr(student_id):
    os.makedirs("qrcodes", exist_ok=True)

    qr = qrcode.make(student_id)
    qr.save(f"qrcodes/{student_id}.png")


# ---------------- UPDATE STATS ----------------
def update_stats():
    try:
        with open("students.csv", "r") as f:
            total_students = sum(1 for line in f) - 1

        stats_label.config(
            text=f"👨‍🎓 Total Students : {total_students}"
        )

    except:
        stats_label.config(
            text="👨‍🎓 Total Students : 0"
        )


# ---------------- ADD STUDENT ----------------
def add_student():
    student_id = entry_id.get().strip()
    name = entry_name.get().strip()
    dept = entry_dept.get().strip()

    if not student_id or not name or not dept:
        messagebox.showwarning(
            "Warning",
            "Please fill all fields"
        )
        return

    # Save student
    with open("students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student_id, name, dept])

    # Generate QR
    generate_qr(student_id)

    # Save photo
    if image_path:
        folder = f"dataset/{name}"
        os.makedirs(folder, exist_ok=True)

        shutil.copy(
            image_path,
            f"{folder}/1.jpg"
        )

    update_stats()

    messagebox.showinfo(
        "Success",
        f"Student Added Successfully ✅\n\nQR Saved:\nqrcodes/{student_id}.png"
    )

    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_dept.delete(0, tk.END)


# ---------------- DELETE STUDENT ----------------
def delete_student():
    sid = entry_id.get().strip()

    if not sid:
        messagebox.showwarning(
            "Warning",
            "Enter Student ID"
        )
        return

    rows = []

    try:
        with open("students.csv", "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                if row["id"] != sid:
                    rows.append(row)

        with open("students.csv", "w", newline="") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["id", "name", "department"]
            )

            writer.writeheader()
            writer.writerows(rows)

        qr_file = f"qrcodes/{sid}.png"

        if os.path.exists(qr_file):
            os.remove(qr_file)

        update_stats()

        messagebox.showinfo(
            "Deleted",
            "Student Removed Successfully ❌"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- RESET ATTENDANCE ----------------
def reset_attendance():
    try:
        with open("attendance.csv", "w") as f:
            f.write("name,date,time\n")

        messagebox.showinfo(
            "Reset",
            "Attendance Cleared Successfully"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


# ================= GUI =================
root = tk.Tk()
root.title("Smart Campus Admin Panel")
root.geometry("450x650")

# ---------------- TITLE ----------------
tk.Label(
    root,
    text="🧑‍💻 ADMIN PANEL",
    font=("Arial", 16, "bold")
).pack(pady=10)

# ---------------- STATS ----------------
stats_label = tk.Label(
    root,
    text="👨‍🎓 Total Students : 0",
    font=("Arial", 10, "bold")
)

stats_label.pack(pady=5)

# ---------------- FORM ----------------
tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root, width=30)
entry_id.pack()

tk.Label(root, text="Student Name").pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack()

tk.Label(root, text="Department").pack()
entry_dept = tk.Entry(root, width=30)
entry_dept.pack()

# ---------------- PHOTO ----------------
tk.Button(
    root,
    text="📷 Select Photo",
    command=select_image
).pack(pady=5)

label_img = tk.Label(
    root,
    text="No Image Selected"
)

label_img.pack()

# ---------------- ADD ----------------
tk.Button(
    root,
    text="✅ Add Student",
    bg="green",
    fg="white",
    command=add_student
).pack(pady=10)

# ---------------- FACE ----------------
tk.Button(
    root,
    text="📸 Capture Face",
    command=lambda: subprocess.Popen(
        ["python", "capture_face.py"]
    )
).pack(pady=5)

tk.Button(
    root,
    text="🧠 Train Face Model",
    command=lambda: subprocess.Popen(
        ["python", "train_model.py"]
    )
).pack(pady=5)

# ---------------- SEARCH ----------------
tk.Button(
    root,
    text="🔍 Student Overview",
    command=lambda: subprocess.Popen(
        ["python", "student_overview.py"]
    )
).pack(pady=5)

# ---------------- ATTENDANCE ----------------
tk.Button(
    root,
    text="📋 Live Attendance",
    command=lambda: subprocess.Popen(
        ["python", "live_attendance.py"]
    )
).pack(pady=5)

# ---------------- DASHBOARD ----------------
tk.Button(
    root,
    text="📊 Dashboard Analytics",
    command=lambda: subprocess.Popen(
        ["python", "core/dashboard.py"]
    )
).pack(pady=5)

# ---------------- DELETE ----------------
tk.Button(
    root,
    text="🗑 Delete Student",
    bg="red",
    fg="white",
    command=delete_student
).pack(pady=5)

# ---------------- RESET ----------------
tk.Button(
    root,
    text="🔄 Reset Attendance",
    command=reset_attendance
).pack(pady=5)

# ---------------- OPEN QR ----------------
tk.Button(
    root,
    text="📂 Open QR Folder",
    command=lambda: os.startfile("qrcodes")
).pack(pady=5)

# ---------------- LOAD STATS ----------------
update_stats()

root.mainloop()