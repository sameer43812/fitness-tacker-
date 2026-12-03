"""Monthly summaries and CSV export."""
import csv

FIELDS = [
    "log_date", "steps", "water_glasses", "sleep_hours",
    "activity", "activity_minutes", "notes",
]


def export_csv(db, path):
    rows = db.list_logs(limit=1000000)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row[field] for field in FIELDS})
    return len(rows)


def format_month_summary(db, month):
    summary = db.month_summary(month)
    if summary["days_logged"] == 0:
        return f"No fitness logs found for {month}."
    return "\n".join([
        f"=== Fitness Summary for {month} ===",
        f"Days logged: {summary['days_logged']}",
        f"Total steps: {summary['total_steps']:,}",
        f"Average steps per logged day: {summary['average_steps']:,.0f}",
        f"Water glasses recorded: {summary['total_water_glasses']:,}",
        f"Average sleep recorded: {summary['average_sleep_hours']:.1f} hours/day",
        f"Workout activity recorded: {summary['total_activity_minutes']} minutes",
    ])
