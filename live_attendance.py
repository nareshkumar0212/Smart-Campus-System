import tkinter as tk
from tkinter import ttk
import sqlite3

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name, date, time FROM attendance")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", "end", values=row)

    conn.close()

    # 🔄 AUTO REFRESH EVERY 3 SECONDS
    root.after(3000, load_data)


root = tk.Tk()
root.title("Live Attendance")
root.geometry("400x300")

tree = ttk.Treeview(root, columns=("Name", "Date", "Time"), show="headings")
tree.heading("Name", text="Name")
tree.heading("Date", text="Date")
tree.heading("Time", text="Time")

tree.pack(fill="both", expand=True)

load_data()

root.mainloop()