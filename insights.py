
def analyze_weekly_changes(weekly_report):
    """
    Identify significant week-to-week attendance changes.
    These are rule-based suggestions, not verified explanations.
    """

    weeks = list(weekly_report.keys())
    insights = []

    for index in range(1, len(weeks)):
        previous_week = weeks[index - 1]
        current_week = weeks[index]

        previous_rate = weekly_report[previous_week][
            "attendance_rate"
        ]

        current_rate = weekly_report[current_week][
            "attendance_rate"
        ]

        difference = current_rate - previous_rate

        if difference <= -15:
            message = (
                f"Attendance dropped by {abs(difference):.2f}% "
                f"from {previous_week} to {current_week}. "
                "This may indicate an emerging attendance concern. "
                "Staff should review the underlying records."
            )

            insights.append({
                "week": current_week,
                "change": round(difference, 2),
                "severity": "High",
                "suggestion": message
            })

        elif difference >= 15:
            message = (
                f"Attendance improved by {difference:.2f}% "
                f"from {previous_week} to {current_week}. "
                "Staff can review the period for possible "
                "positive contributing factors."
            )

            insights.append({
                "week": current_week,
                "change": round(difference, 2),
                "severity": "Positive",
                "suggestion": message
            })

        else:
            insights.append({
                "week": current_week,
                "change": round(difference, 2),
                "severity": "Normal",
                "suggestion": (
                    "No significant week-to-week attendance "
                    "change detected."
                )
            })

    return insights
