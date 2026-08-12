@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cls

echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║                                                                            ║
echo ║        MTSU STUDENT ANALYTICS DASHBOARD - SETUP & LAUNCHER                ║
echo ║                                                                            ║
echo ║                         Version 1.0 - Windows                             ║
echo ║                                                                            ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

echo [INFO] Script Location: %SCRIPT_DIR%
echo.

REM ============================================================================
REM CHECK PREREQUISITES
REM ============================================================================
echo [STEP 1/5] Checking Prerequisites...
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python %PYTHON_VERSION% found

REM Check Node.js
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed or not in PATH
    echo Please install Node.js 18+ from https://nodejs.org
    pause
    exit /b 1
)
for /f "tokens=1" %%i in ('node --version') do set NODE_VERSION=%%i
echo [OK] Node.js %NODE_VERSION% found

REM Check PostgreSQL
psql --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] PostgreSQL is not in PATH
    echo Make sure PostgreSQL service is running
    echo To check: Services app ^(services.msc^) - look for "postgresql-x64"
) else (
    for /f "tokens=3" %%i in ('psql --version') do set PSQL_VERSION=%%i
    echo [OK] PostgreSQL %PSQL_VERSION% found
)

echo.

REM ============================================================================
REM SETUP BACKEND
REM ============================================================================
echo [STEP 2/5] Setting up Backend...
echo.

if not exist backend (
    echo [ERROR] backend folder not found
    echo Make sure you run this from the project root directory
    pause
    exit /b 1
)

cd backend

REM Check if venv exists
if not exist .venv (
    echo [INFO] Creating Python virtual environment...
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)

REM Activate venv
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated

REM Install Python dependencies
echo [INFO] Installing Python dependencies...
pip install -q -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install Python dependencies
    pause
    exit /b 1
)
echo [OK] Python dependencies installed

cd ..
echo.

REM ============================================================================
REM SETUP FRONTEND
REM ============================================================================
echo [STEP 3/5] Setting up Frontend...
echo.

if not exist frontend (
    echo [ERROR] frontend folder not found
    pause
    exit /b 1
)

cd frontend

REM Check if node_modules exists
if not exist node_modules (
    echo [INFO] Installing Node.js dependencies...
    call npm install --legacy-peer-deps >nul 2>&1
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install Node.js dependencies
        pause
        exit /b 1
    )
    echo [OK] Node.js dependencies installed
) else (
    echo [OK] Node.js dependencies already installed
)

cd ..
echo.

REM ============================================================================
REM CHECK DATABASE
REM ============================================================================
echo [STEP 4/5] Checking Database Setup...
echo.

cd backend

REM Check if tables exist by trying to connect
python -c "from app import create_app, db; app = create_app(); print('[OK] Database tables exist')" >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Database tables not found
    echo.
    echo Do you want to setup the database now?
    echo Press Y to setup, N to skip (you can setup later manually)
    echo.
    choice /C YN /N /M "Setup database? (Y/N): "
    
    if errorlevel 2 (
        echo Skipping database setup
        echo To setup later, run:
        echo   cd backend
        echo   .\.venv\Scripts\activate
        echo   python setup_db.py
        echo   python seed_from_excel.py
    ) else if errorlevel 1 (
        echo [INFO] Setting up database...
        .venv\Scripts\python.exe setup_db.py
        if %errorlevel% equ 0 (
            echo [INFO] Seeding data from Excel...
            .venv\Scripts\python.exe seed_from_excel.py
            echo [OK] Database setup complete
        ) else (
            echo [ERROR] Database setup failed
            echo Make sure PostgreSQL is running and database exists
            pause
            exit /b 1
        )
    )
)

cd ..
echo.

REM ============================================================================
REM START SERVERS
REM ============================================================================
echo [STEP 5/5] Starting Servers...
echo.
echo [INFO] Starting Backend Server on http://localhost:5000
echo [INFO] Starting Frontend on http://localhost:3000
echo.
echo ════════════════════════════════════════════════════════════════════════════
echo.

REM Start backend in a new window
echo [INFO] Launching Backend in new window...
start "MTSU Backend - Flask" cmd /k "cd backend && .venv\Scripts\activate && python run.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start frontend in a new window
echo [INFO] Launching Frontend in new window...
start "MTSU Frontend - React" cmd /k "cd frontend && npm start"

REM Wait for frontend to start
timeout /t 5 /nobreak

REM Open browser
echo [INFO] Opening browser...
timeout /t 2 /nobreak

REM Try to open with default browser
start http://localhost:3000

echo.
echo ════════════════════════════════════════════════════════════════════════════
echo.
echo ✓ DASHBOARD STARTING!
echo.
echo Frontend URL: http://localhost:3000
echo Backend API: http://localhost:5000/api
echo.
echo [TIPS]
echo  • Both servers are running in separate windows
echo  • Keep them running while using the dashboard
echo  • Close the windows to stop the servers
echo  • Ctrl+C in terminal windows stops individual servers
echo  • Check browser console for any errors (F12)
echo  • Backend logs show in the Backend window
echo  • Frontend logs show in the Frontend window
echo.
echo ════════════════════════════════════════════════════════════════════════════
echo.
echo Dashboard should open automatically in 5 seconds...
echo If not, navigate to: http://localhost:3000
echo.

REM Keep this window open
timeout /t 10 /nobreak

echo.
echo You can close this window now. Both servers will continue running.
echo.

pause
