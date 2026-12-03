# Fitness Tracker

A command-line Python project for recording daily fitness activity locally.

## Features

- Add or update one daily log with steps, water glasses, sleep hours, workout name, workout duration, and notes
- View one date or the 30 most recent logs
- View a monthly summary with totals and averages
- Export saved logs to CSV
- Store data locally in SQLite; no external packages are required

## Requirements

Python 3.8 or newer.

## Run on Windows

If the Python launcher is installed, double-click `run_fitness_tracker.bat`, or open a terminal in this folder and run:

```powershell
py -3 main.py
```

The application creates `fitness.db` in this folder. Use menu option `0` to exit. The database and CSV export may contain personal information; keep them private and use sample data in screenshots or demonstrations.

## Project structure

```text
main.py
run_fitness_tracker.bat
fitness_tracker/
  cli.py       menu, input checks, and user interaction
  database.py  SQLite table and data operations
  reports.py   monthly summary and CSV export
README.md
PROJECT_REPORT.md
PROJECT_REPORT.pdf
```

This application records information entered by the user. It does not provide medical advice or evaluate whether a person's activity or sleep is sufficient.
