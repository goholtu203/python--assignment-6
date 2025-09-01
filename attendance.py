"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {1:{"name": "Shalom", "present_days": [], "absent_days": []} }
def register_student(student_id, name):
    """Register a student in the system."""
    if student_id not in attendance:
        attendance.update({
            student_id:{
            "name": name,
            "present_days": [],
            "absent_days": []
        }})
        print(f"Student with name {name} is successfully registered! Your Unique ID is {student_id}")
    else:
        print(f"ID {student_id} and name {name} is already registered")
    print(attendance)
register_student(2, "John")
def mark_present(*student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    # implement logic
    for id in student_ids:
        if id in attendance:
            attendance[id]["present_days"].append(today)
            if today in attendance[id]["absent_days"]:
                attendance[id]["absent_days"].remove(today)
        else:
            print(f"Student id {id} not found")
    print(attendance)
mark_present(1, 2, 3)

def mark_absent(*student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    #implement logic
    for id in student_ids:
        if id in attendance:
            if today not in attendance[id]["absent_days"]:
                attendance[id]["absent_days"].append(today)
            if today in attendance[id]["present_days"]:
                attendance[id]["present_days"].remove(today)
        else:
            print(f"Student id {id} not found")
    print(attendance)
mark_absent(1)

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}
    # implement logic
    if "student_id" in kwargs:
            id = kwargs['student_id']
            report[id]= attendance[id]

    return report
get_report(student_id=2)
