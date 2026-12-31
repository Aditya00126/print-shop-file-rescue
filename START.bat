@echo off
rem Double-click this file to open the tool.
cd /d "%~dp0"
title Print-Shop File Rescue
py -3 --version >nul 2>nul
if not errorlevel 1 (
    py -3 app.py
    goto end
)
python --version >nul 2>nul
if not errorlevel 1 (
    python app.py
    goto end
)
echo Python is not installed.
echo Get it free from https://www.python.org/downloads/
echo Tick "Add python.exe to PATH" while installing, then try again.
:end
echo.
pause
