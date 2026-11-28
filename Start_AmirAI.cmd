
@echo off
title Amir AI Launcher

cd /d "%~dp0"

echo =================================
echo          AMIR AI
echo =================================
echo.
echo Activating Python Virtual Environment...

call ".venv\Scripts\activate.bat"

echo.
echo Starting Amir AI...
echo.

python run.py

echo.
echo Amir AI has stopped.
pause
