import pandas as pd

def generate_excel_report():
    try:
        df = pd.read_csv("attendance.csv")

        # Convert date column
        df["date"] = pd.to_datetime(df["date"])

        # Save to Excel
        df.to_excel("Attendance_Report.xlsx", index=False)

        print("Excel Report Generated ✅")

    except Exception as e:
        print("Error generating report:", e)