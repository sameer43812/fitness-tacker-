"""Interactive command-line interface."""
from datetime import date, datetime

from .database import Database
from .reports import export_csv, format_month_summary

MENU = """
+--------------------------------------+
|          FITNESS TRACKER             |
+--------------------------------------+
 1. Add or update a daily log
 2. View a daily log
 3. View recent logs
 4. View a monthly summary
 5. Export logs to CSV
 0. Exit
"""


def ask_date(prompt, default=None):
    default = default or date.today().isoformat()
    while True:
        value = input(f"{prompt} [YYYY-MM-DD, default {default}]: ").strip() or default
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("  Please use the date format YYYY-MM-DD.")


def ask_month(prompt):
    default = date.today().strftime("%Y-%m")
    while True:
        value = input(f"{prompt} [YYYY-MM, default {default}]: ").strip() or default
        try:
            datetime.strptime(value, "%Y-%m")
            return value
        except ValueError:
            print("  Please use the month format YYYY-MM.")


def ask_int(prompt, default=0):
    while True:
        raw = input(f"{prompt} [default {default}]: ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("  Enter a whole number that is zero or greater.")


def ask_sleep(default=0.0):
    while True:
        raw = input(f"Sleep hours (0 to 24) [default {default:g}]: ").strip()
        if not raw:
            return default
        try:
            value = float(raw)
            if not 0 <= value <= 24:
                raise ValueError
            return value
        except ValueError:
            print("  Enter a number from 0 to 24.")


def add_or_update_log(db):
    log_date = ask_date("Date")
    previous = db.get_log(log_date)
    if previous:
        print("  A log exists for this date. Press Enter to keep any current value.")
    steps = ask_int("Steps", previous["steps"] if previous else 0)
    water = ask_int("Water glasses", previous["water_glasses"] if previous else 0)
    sleep = ask_sleep(previous["sleep_hours"] if previous else 0.0)
    activity_default = previous["activity"] if previous else "None"
    activity = input(f"Workout/activity name [default {activity_default}]: ").strip() or activity_default
    minutes = ask_int("Activity duration in minutes", previous["activity_minutes"] if previous else 0)
    notes_default = previous["notes"] if previous else ""
    notes = input(f"Notes [default {notes_default}]: ").strip() or notes_default
    db.save_log(log_date, steps, water, sleep, activity, minutes, notes)
    print(f"  Daily log saved for {log_date}.")


def show_log(db):
    log_date = ask_date("Date")
    row = db.get_log(log_date)
    if not row:
        print("  No log found for that date.")
        return
    print(f"\nFitness log for {row['log_date']}")
    print(f"  Steps: {row['steps']:,}")
    print(f"  Water: {row['water_glasses']} glasses")
    print(f"  Sleep recorded: {row['sleep_hours']:g} hours")
    print(f"  Activity: {row['activity']} ({row['activity_minutes']} minutes)")
    print(f"  Notes: {row['notes'] or '-'}")


def show_recent(db):
    rows = db.list_logs()
    if not rows:
        print("  No fitness logs yet.")
        return
    print(f"\n{'Date':<12} {'Steps':>9} {'Water':>8} {'Sleep':>8} {'Activity':<18} {'Minutes':>8}")
    print("-" * 70)
    for row in rows:
        activity = row["activity"][:18]
        print(f"{row['log_date']:<12} {row['steps']:>9,} {row['water_glasses']:>8} "
              f"{row['sleep_hours']:>7.1f}h {activity:<18} {row['activity_minutes']:>8}")


def run(db_path="fitness.db"):
    db = Database(db_path)
    try:
        while True:
            print(MENU)
            choice = input("Choose an option: ").strip()
            if choice == "0":
                print("Goodbye!")
                break
            if choice == "1":
                add_or_update_log(db)
            elif choice == "2":
                show_log(db)
            elif choice == "3":
                show_recent(db)
            elif choice == "4":
                print(format_month_summary(db, ask_month("Month")))
            elif choice == "5":
                path = input("CSV file name [fitness_logs.csv]: ").strip() or "fitness_logs.csv"
                count = export_csv(db, path)
                print(f"  Exported {count} logs to {path}.")
            else:
                print("  Invalid option.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
    finally:
        db.close()
