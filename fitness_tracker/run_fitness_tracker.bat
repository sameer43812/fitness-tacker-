@echo off
cd /d "%~dp0"
py -3 main.py
if errorlevel 1 echo Python was not found or the app could not start. Install Python 3.8 or newer, then try again.
pause
