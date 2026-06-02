import pandas as pd
from datetime import datetime

data = pd.read_csv("students.csv")

present_students = input(
    "Enter present student names separated by comma: "
)

present_list = [
    name.strip().lower()
    for name in present_students.split(",")
]

student_names = data["Name"].str.lower().tolist()

invalid_names = [
    name for name in present_list
    if name not in student_names
]

data["Attendance"] = data["Name"].apply(
    lambda x: "Present"
    if x.lower() in present_list
    else "Absent"
)

present_count = (data["Attendance"] == "Present").sum()

absent_count = (data["Attendance"] == "Absent").sum()

total_students = len(data)

attendance_percentage = (
    present_count / total_students
) * 100

current_time = datetime.now()

print("\nSMART ATTENDANCE REPORT")
print(data)

print(f"\nDate & Time: {current_time}")

print(f"\nTotal Students: {total_students}")

print(f"Present Students: {present_count}")

print(f"Absent Students: {absent_count}")

print(
    f"Attendance Percentage: {attendance_percentage:.2f}%"
)

if invalid_names:
    print(
        "\nInvalid Student Names:",
        ", ".join(invalid_names)
    )

data.to_csv("updated_attendance.csv", index=False)

print("\nAttendance saved successfully!")