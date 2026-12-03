"""SQLite storage for daily fitness logs."""
import sqlite3


class Database:
    def __init__(self, path="fitness.db"):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        self.conn.execute(
            """CREATE TABLE IF NOT EXISTS daily_logs (
                log_date TEXT PRIMARY KEY,
                steps INTEGER NOT NULL CHECK (steps >= 0),
                water_glasses INTEGER NOT NULL CHECK (water_glasses >= 0),
                sleep_hours REAL NOT NULL CHECK (sleep_hours >= 0 AND sleep_hours <= 24),
                activity TEXT NOT NULL,
                activity_minutes INTEGER NOT NULL CHECK (activity_minutes >= 0),
                notes TEXT NOT NULL DEFAULT ''
            )"""
        )
        self.conn.commit()

    def save_log(self, log_date, steps, water_glasses, sleep_hours,
                 activity, activity_minutes, notes=""):
        self.conn.execute(
            """INSERT INTO daily_logs
               (log_date, steps, water_glasses, sleep_hours, activity, activity_minutes, notes)
               VALUES (?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT(log_date) DO UPDATE SET
                 steps=excluded.steps,
                 water_glasses=excluded.water_glasses,
                 sleep_hours=excluded.sleep_hours,
                 activity=excluded.activity,
                 activity_minutes=excluded.activity_minutes,
                 notes=excluded.notes""",
            (log_date, steps, water_glasses, sleep_hours, activity, activity_minutes, notes),
        )
        self.conn.commit()

    def get_log(self, log_date):
        return self.conn.execute(
            "SELECT * FROM daily_logs WHERE log_date = ?", (log_date,)
        ).fetchone()

    def list_logs(self, month=None, limit=30):
        if month:
            return self.conn.execute(
                "SELECT * FROM daily_logs WHERE log_date LIKE ? ORDER BY log_date DESC LIMIT ?",
                (month + "%", limit),
            ).fetchall()
        return self.conn.execute(
            "SELECT * FROM daily_logs ORDER BY log_date DESC LIMIT ?", (limit,)
        ).fetchall()

    def month_summary(self, month):
        return self.conn.execute(
            """SELECT COUNT(*) AS days_logged,
                      COALESCE(SUM(steps), 0) AS total_steps,
                      COALESCE(AVG(steps), 0) AS average_steps,
                      COALESCE(SUM(water_glasses), 0) AS total_water_glasses,
                      COALESCE(AVG(sleep_hours), 0) AS average_sleep_hours,
                      COALESCE(SUM(activity_minutes), 0) AS total_activity_minutes
               FROM daily_logs WHERE log_date LIKE ?""",
            (month + "%",),
        ).fetchone()

    def close(self):
        self.conn.close()
