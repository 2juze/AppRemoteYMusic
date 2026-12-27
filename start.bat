
@echo off
chcp 65001 > nul
title AppRemoteYMusic

cd /d "%~dp0"

echo.
echo ==========================================
echo          MUSIC REMOTE
echo ==========================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo Program is not installed!
    echo Please run Install.bat first.
    pause
    exit /b 1
)

echo Starting PC Music Remote...
echo.
echo Keep this window open while using the app.
echo.

".venv\Scripts\python.exe" -m windows_companion.api.server

echo.
echo PC Music Remote has stopped.
pause
