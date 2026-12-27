
@echo off
chcp 65001 > nul
title AppRemoteYmusic - Installer

echo.
echo ==========================================
echo       MUSIC REMOTE - INSTALLER
echo ==========================================
echo.

cd /d "%~dp0"

echo [1/4] Checking Python...

where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3.12"
    goto python_found
)

where python >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=python"
    goto python_found
)

echo.
echo Python 3.12 was not found.
echo Please install Python 3.12 from:
echo https://www.python.org/downloads/release/python-31210/
echo.
echo During installation, enable:
echo Add python.exe to PATH
echo.
pause
exit /b 1

:python_found
echo Python found.

echo.
echo [2/4] Creating virtual environment...

if not exist ".venv\Scripts\python.exe" (
    %PYTHON% -m venv .venv
    if errorlevel 1 goto error
)

echo.
echo [3/4] Installing dependencies...

".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error

".venv\Scripts\python.exe" -m pip install -r requirements-windows.txt
if errorlevel 1 goto error

echo.
echo [4/4] Installation completed!

echo.
echo ==========================================
echo       MUSIC REMOTE IS READY!
echo ==========================================
echo.
echo You can now launch Start.bat
echo.

pause
exit /b 0

:error
echo.
echo INSTALLATION FAILED!
echo Check the error messages above.
echo.
pause
exit /b 1
