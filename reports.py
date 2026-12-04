
from collections import defaultdict
from datetime import datetime


def get_weekly_attendance(records):
    """Group attendance records by calendar week."""
    weekly_data = defaultdict(list)

    for record in records:
        date = datetime.strptime(
            record["date"], "%Y-%m-%d"
        )

        year, week, _ = date.isocalendar()
        week_key = f"{year}-W{week:02d}"

        weekly_data[week_key].append(record)

    return dict(sorted(weekly_data.items()))


def generate_weekly_report(records):
    """Generate attendance statistics for each week."""
    weekly_data = get_weekly_attendance(records)

    report = {}

    for week, entries in weekly_data.items():
        total = len(entries)

        present = sum(
            1 for item in entries
            if item["status"].strip().title() == "Present"
        )

        late = sum(
            1 for item in entries
            if item["status"].strip().title() == "Late"
        )

        absent = sum(
            1 for item in entries
            if item["status"].strip().title() == "Absent"
        )

        attendance_rate = round(
            (present + late) / total * 100, 2
        )

        report[week] = {
            "present": present,
            "late": late,
            "absent": absent,
            "attendance_rate": attendance_rate
        }

    return report
