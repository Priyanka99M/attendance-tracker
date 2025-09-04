import pandas as pd
from datetime import datetime
import os

CSV_FILE = "attendance.csv"
REPORTS_DIR = "reports"

# Ensure reports folder exists
if not os.path.exists(REPORTS_DIR):
    os.makedirs(REPORTS_DIR)

# Function to mark attendance
def mark_attendance():
    date = datetime.now().strftime("%Y-%m-%d")
    name = input("Enter student name: ")
    status = input("Enter status (Present/Absent): ").capitalize()

    if status not in ["Present", "Absent"]:
        print("Invalid status! Please enter 'Present' or 'Absent'.")
        return

    new_entry = pd.DataFrame([[date, name, status]], columns=["Date", "Student_Name", "Status"])

    if os.path.exists(CSV_FILE):
        new_entry.to_csv(CSV_FILE, mode='a', header=False, index=False)
    else:
        new_entry.to_csv(CSV_FILE, index=False)

    print(f"Attendance marked for {name} on {date} as {status}.")

# Function to view attendance
def view_attendance():
    if not os.path.exists(CSV_FILE):
        print("No attendance records found!")
        return
    df = pd.read_csv(CSV_FILE)
    print("\nCurrent Attendance Records:")
    print(df)

# Function to generate summary report
# Function to generate summary report with trends and anomalies
def generate_summary():
    if not os.path.exists(CSV_FILE):
        print("No attendance data available to generate report.")
        return

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("Attendance file is empty.")
        return

    # Group by student and count Present/Absent
    summary = df.groupby(["Student_Name", "Status"]).size().unstack(fill_value=0)
    summary["Total"] = summary["Present"] + summary["Absent"]
    summary["Attendance %"] = (summary["Present"] / summary["Total"]) * 100

    # Identify trends
    highest_attendance = summary["Attendance %"].idxmax()
    lowest_attendance = summary["Attendance %"].idxmin()

    # Detect anomalies: Attendance < 75%
    summary["Anomaly"] = summary["Attendance %"].apply(
        lambda x: "⚠️ Below 75%" if x < 75 else ""
    )

    # Add overall stats
    report_stats = {
        "Total Students": summary.shape[0],
        "Class Average Attendance %": round(summary["Attendance %"].mean(), 2),
        "Top Performer": highest_attendance,
        "Lowest Performer": lowest_attendance,
    }

    # Save report
    report_name = f"{REPORTS_DIR}/attendance_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    summary.to_csv(report_name)

    print(f"\n✅ Summary report generated: {report_name}\n")
    print("📊 Attendance Overview:\n", summary)
    print("\nClass Statistics:")
    for key, value in report_stats.items():
        print(f"- {key}: {value}")

    # Highlight anomalies directly in CLI
    anomalies = summary[summary["Anomaly"] != ""]
    if not anomalies.empty:
        print("\n⚠️ Attendance Anomalies Detected (Below 75%):")
        print(anomalies[["Present", "Absent", "Attendance %", "Anomaly"]])
    else:
        print("\n🎉 No anomalies detected! All students have attendance >= 75%.")

# CLI Menu
def menu():
    while True:
        print("\n--- Attendance Tracker ---")
        print("1. Mark Attendance")
        print("2. View Attendance")
        print("3. Generate Summary Report")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            mark_attendance()
        elif choice == '2':
            view_attendance()
        elif choice == '3':
            generate_summary()
        elif choice == '4':
            print("Exiting Attendance Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    menu()

