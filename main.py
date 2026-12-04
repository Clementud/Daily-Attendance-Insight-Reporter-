
from attendance import (
    import_attendance,
    calculate_student_summary,
    calculate_late_arrivals
)

from reports import generate_weekly_report

from insights import analyze_weekly_changes


def main():
    filename = "sample_attendance.csv"

    print("=" * 55)
    print("       DAILY ATTENDANCE INSIGHT REPORTER")
    print("=" * 55)

    # Import attendance data
    records = import_attendance(filename)

    print(f"\nSuccessfully imported {len(records)} records.")

    # Student summaries
    summaries = calculate_student_summary(records)

    print("\n--- STUDENT ATTENDANCE SUMMARY ---")

    for student_id, data in summaries.items():
        print(f"\nStudent: {data['name']}")
        print(f"ID: {student_id}")
        print(f"Present: {data['present']}")
        print(f"Absent: {data['absent']}")
        print(f"Late: {data['late']}")
        print(
            f"Attendance Rate: "
            f"{data['attendance_percentage']}%"
        )

    # Late arrival analysis
    late_data = calculate_late_arrivals(records)

    print("\n--- LATE ARRIVAL ANALYSIS ---")

    if late_data:
        for student_id, count in late_data.items():
            print(f"Student {student_id}: {count} late arrivals")
    else:
        print("No late arrivals recorded.")

    # Weekly report
    weekly_report = generate_weekly_report(records)

    print("\n--- WEEKLY ATTENDANCE REPORT ---")

    for week, data in weekly_report.items():
        print(f"\nWeek: {week}")
        print(f"Present: {data['present']}")
        print(f"Absent: {data['absent']}")
        print(f"Late: {data['late']}")
        print(f"Attendance Rate: {data['attendance_rate']}%")

    # Attendance insights
    insights = analyze_weekly_changes(weekly_report)

    print("\n--- ATTENDANCE INSIGHTS ---")

    for insight in insights:
        print(f"\nWeek: {insight['week']}")
        print(f"Severity: {insight['severity']}")
        print(f"Change: {insight['change']}%")
        print(f"Insight: {insight['suggestion']}")

    print("\n" + "=" * 55)
    print("REPORT GENERATION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()
