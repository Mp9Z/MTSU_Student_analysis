@echo off
REM Quick Start - Backend
cd backend
set FLASK_APP=run.py
set FLASK_ENV=development
c:/python314/python.exe -m flask run --host=0.0.0.0 --port=5000
pause
