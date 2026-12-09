@echo off
REM Weighbridge PC launcher: gets the latest code from GitHub, then starts the app.
REM If there is no internet the pull fails and the app starts with the last version.
chcp 65001 >nul
cd /d "%~dp0"
title Al Mohandes Mills - Weighbridge

where git >nul 2>&1
if errorlevel 1 (
    echo Git is not installed - starting without updating.
) else (
    echo Checking for updates...
    git pull --ff-only
    if errorlevel 1 echo Update failed - starting with the current version.
)

python app.py
pause
