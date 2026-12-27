
@echo off
chcp 65001 > nul
title AppRemoteYmusic - Uninstaller

cd /d "%~dp0"

echo.
echo ==========================================
echo       MUSIC REMOTE - UNINSTALLER
echo ==========================================
echo.
echo This will remove the Python environment.
echo Your project files will remain untouched.
echo.

choice /C YN /M "Are you sure you want to continue?"
if errorlevel 2 exit /b 0

if exist ".venv" (
    rmdir /s /q ".venv"
)

echo.
echo PC Music Remote environment removed.
echo.
pause
