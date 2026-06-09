import tkinter as tk
import csv
import os
from tkinter import messagebox
from PIL import Image, ImageTk


def get_attendance_percent(name):
    try:
        import pandas as pd
        df = pd.read_csv("attendance.csv")

        total_days = df["date"].nunique()
        student_data = df[df["name"] == name]
        attended_days = student_data["date"].nunique()

        if total_days == 0:
            return 0

        percent = (attended_days / total_days) * 100
        return round(percent, 2)

    except:
        return 0


def show_student(student_id):
    root = tk.Tk()
    root.title("Student Overview")
    root.geometry("350x450")

    # -------- FUNCTIONS --------
    def search_student():
        sid = entry_id.get().strip()

        if not sid:
            messagebox.showwarning("Warning", "Enter Student ID")
            return

        found = False

        try:
            with open("students.csv", "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["id"] == sid:

                        # Fill fields
                        entry_name.delete(0, tk.END)
                        entry_name.insert(0, row["name"])

                        entry_dept.delete(0, tk.END)
                        entry_dept.insert(0, row["department"])

                        # -------- LOAD IMAGE --------
                        img_path = f"dataset/{row['name']}/1.jpg"

                        if os.path.exists(img_path):
                            try:
                                img = Image.open(img_path)
                                img = img.resize((130, 130))
                                photo = ImageTk.PhotoImage(img)

                                photo_label.config(image=photo, text="")
                                photo_label.image = photo
                            except:
                                photo_label.config(text="Image Error", image="")
                        else:
                            photo_label.config(text="No Image", image="")

                        # -------- ATTENDANCE % --------
                        percent = get_attendance_percent(row["name"])

                        if percent < 75:
                            attendance_label.config(
                                text=f"Attendance: {percent}% ⚠ LOW",
                                fg="red"
                            )
                        else:
                            attendance_label.config(
                                text=f"Attendance: {percent}% ✅",
                                fg="green"
                            )

                        found = True
                        break

            if not found:
                messagebox.showerror("Error", "Student not found ❌")

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def update_student():
        sid = entry_id.get().strip()
        new_name = entry_name.get().strip()
        new_dept = entry_dept.get().strip()

        if not sid or not new_name or not new_dept:
            messagebox.showwarning("Warning", "Fill all fields")
            return

        rows = []

        try:
            with open("students.csv", "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["id"] == sid:
                        row["name"] = new_name
                        row["department"] = new_dept
                    rows.append(row)

            with open("students.csv", "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["id", "name", "department"])
                writer.writeheader()
                writer.writerows(rows)

            messagebox.showinfo("Success", "Student Updated ✅")

        except Exception as e:
            messagebox.showerror("Error", str(e))


    # -------- UI --------
    tk.Label(root, text="🎓 Student Overview",
             font=("Arial", 16, "bold"),
             fg="blue").pack(pady=10)

    tk.Label(root, text="Student ID").pack()
    entry_id = tk.Entry(root)
    entry_id.pack()

    # Auto-fill scanned ID
    entry_id.insert(0, student_id)

    tk.Button(root, text="🔍 Search", bg="green", fg="white",
              command=search_student).pack(pady=5)

    tk.Label(root, text="Name").pack()
    entry_name = tk.Entry(root)
    entry_name.pack()

    tk.Label(root, text="Department").pack()
    entry_dept = tk.Entry(root)
    entry_dept.pack()

    photo_label = tk.Label(root, text="No Image")
    photo_label.pack(pady=10)

    # ✅ Attendance label (correct place)
    attendance_label = tk.Label(root, text="", font=("Arial", 10))
    attendance_label.pack()

    tk.Button(root, text="💾 Update", bg="orange", fg="white",
              command=update_student).pack(pady=10)

    # 🔥 AUTO SEARCH WHEN OPEN
    search_student()

    root.mainloop()


# ✅ Prevent auto run
if __name__ == "__main__":
    show_student("")

import sys

if __name__ == "__main__":
    sid = sys.argv[1] if len(sys.argv) > 1 else ""
    show_student(sid)