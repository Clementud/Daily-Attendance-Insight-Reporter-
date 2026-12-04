
import csv
from datetime import datetime


def import_attendance(filename):
    """Import attendance records from a CSV file."""
    records = []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "student_id", "student_name",
            "date", "status", "arrival_time"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV is missing required columns.")

        for row in reader:
            status = row["status"].strip().title()

            if status not in {"Present", "Absent", "Late"}:
                raise ValueError(f"Invalid attendance status: {status}")

            datetime.strptime(row["date"], "%Y-%m-%d")

            if status == "Late":
                if not row["arrival_time"].strip():
                    raise ValueError("Late records need an arrival time.")

                datetime.strptime(row["arrival_time"], "%H:%M")

            records.append(row)

    return records


def calculate_student_summary(records):
    """Calculate attendance statistics for each student."""
    summary = {}

    for record in records:
        student_id = record["student_id"]

        if student_id not in summary:
            summary[student_id] = {
                "name": record["student_name"],
                "present": 0,
                "absent": 0,
                "late": 0,
                "total": 0
            }

        summary[student_id]["total"] += 1

        status = record["status"].strip().title()

        if status == "Present":
            summary[student_id]["present"] += 1

        elif status == "Absent":
            summary[student_id]["absent"] += 1

        elif status == "Late":
            summary[student_id]["late"] += 1

    for student in summary.values():
        total = student["total"]

        student["attendance_percentage"] = round(
            (student["present"] + student["late"]) / total * 100, 2
        )

    return summary


def calculate_late_arrivals(records):
    """Identify students with repeated late arrivals."""
    late_summary = {}

    for record in records:
        if record["status"].strip().title() == "Late":
            student_id = record["student_id"]

            late_summary[student_id] = (
                late_summary.get(student_id, 0) + 1
            )

    return late_summary
