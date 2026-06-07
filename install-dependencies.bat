@echo off
REM Install Dependencies Script
echo Installing Backend Dependencies...
cd backend
c:/python314/python.exe -m pip install -r requirements.txt
cd ..

echo.
echo Installing Frontend Dependencies...
cd frontend
call npm install
cd ..

echo.
echo Setup complete!
echo Run start-backend.bat to start the backend
echo Run start-frontend.bat to start the frontend (in another terminal)
pause
