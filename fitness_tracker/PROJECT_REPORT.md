# Fitness Tracker
## Project Report

**Students**  
1. Yash Bansal — Roll No. `s26cseu2318`  
2. Mohit Kumar — Roll No. `s26cseu2345`  
3. Utkarsh Prabhakar — Roll No. `s26cseu2295`  
4. Sameer Tyagi — Roll No. `S26CSEU2316`  

**Programme:** B.Tech  
**Semester:** 1  
**School:** School of Computer Science Engineering and Technology  
**Academic year:** 2026–2030

## Abstract

Fitness Tracker is a command-line application for keeping daily records of steps, water glasses, sleep hours, and workout activity. It saves entries in a local SQLite database, lets users review individual dates or recent records, summarizes logged information by month, and exports records to CSV. The application is written in Python and uses the standard library.

## Introduction

People may want a simple way to keep personal activity notes together and review them over time. This project offers a menu-based tool that stores user-entered daily records and presents basic totals and averages. It is designed as an introductory programming project and does not assess health or provide medical guidance.

## Problem Statement

Daily activity details can be spread across notes or forgotten. A simple local program can make it easier to record and retrieve these details in a consistent format. This project stores a daily log and provides basic date-based and monthly views.

## Objectives

- Record steps, water glasses, sleep hours, workout activity, duration, and optional notes for a date.
- Save and retrieve daily records using SQLite.
- Allow an existing date's log to be updated.
- Display a daily record, recent records, and monthly totals or averages.
- Export saved records to a CSV file.

## Scope and Tools

The program runs in a terminal on one computer. Python handles the menu, input validation, and report formatting. SQLite stores the records locally through Python's `sqlite3` module. Python's `csv` module creates exports. No external package installation is needed. The application does not connect to a wearable device, online account, or health service.

## System Design

The user selects a menu option. The command-line interface collects and validates the values, then calls the database module to read or save records. The reports module calculates a monthly summary or writes all saved rows to a CSV file.

| Module | Responsibility |
|---|---|
| `cli.py` | Displays the menu, validates input, and shows daily or recent records. |
| `database.py` | Creates the SQLite table and saves or retrieves daily logs. |
| `reports.py` | Calculates monthly summary values and exports logs to CSV. |
| `main.py` | Starts the application. |

## Data Stored

Each daily entry includes a date, step count, number of water glasses, sleep hours, workout or activity name, activity duration in minutes, and optional notes. The date is the unique key. Saving another log for that same date updates the existing entry instead of creating a duplicate date.

## How It Works

1. The user chooses an action from the menu.
2. For a new or updated log, the program asks for a date and daily values. It checks that counts and activity minutes are non-negative, and that sleep hours are between 0 and 24.
3. The database saves the entry in `fitness.db`.
4. The user can view one date, see recent entries, review monthly totals and averages, or export records to CSV.

The monthly averages are calculated over dates that have a saved log. The program reports recorded values only; it does not compare them with recommended targets.

## How to Run

1. Install Python 3.8 or newer.
2. Open a terminal in the folder containing `main.py`.
3. Run `python main.py`.
4. Select an option from the menu and follow the prompts.
5. The database file `fitness.db` is created in the project folder.

## Limitations and Future Improvements

This version is a single-user command-line application. Users enter records manually; the program does not read data from phones or fitness devices. Future versions could add a graphical interface, optional user-defined targets, charts, or device data import. Any targets would be user-entered settings and should not be treated as medical advice.

## Conclusion

Fitness Tracker demonstrates how a Python program can collect structured daily information, store it in SQLite, retrieve records by date, calculate monthly summaries, and export data to CSV. The small modules keep interaction, storage, and reporting responsibilities organized.
