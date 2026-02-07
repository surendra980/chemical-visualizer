@echo off
echo Starting Chemical Equipment Visualizer...
echo.

echo Starting Backend Server...
start cmd /k "cd backend && venv\Scripts\activate && py manage.py runserver"

timeout /t 5 /nobreak > nul

echo Starting Web Frontend...
start cmd /k "cd frontend-web && npm start"

echo.
echo All services started!
echo Backend: http://localhost:8000
echo Web Frontend: http://localhost:3000
echo.
echo To start Desktop app, run: cd frontend-desktop && venv\Scripts\activate && py main.py
echo.
pause
