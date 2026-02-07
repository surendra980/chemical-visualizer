@echo off
echo ========================================
echo Chemical Equipment Visualizer Setup
echo ========================================
echo.

echo [1/3] Setting up Backend...
cd backend
py -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
call deactivate
cd ..
echo Backend setup complete!
echo.

echo [2/3] Setting up Web Frontend...
cd ..\frontend-web
call npm install
echo Web frontend setup complete!
echo.

echo [3/3] Setting up Desktop Frontend...
cd frontend-desktop
py -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
call deactivate
cd ..
echo Desktop frontend setup complete!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo 1. Backend: cd backend ^&^& venv\Scripts\activate ^&^& py manage.py runserver
echo 2. Web: cd frontend-web ^&^& npm start
echo 3. Desktop: cd frontend-desktop ^&^& venv\Scripts\activate ^&^& py main.py
echo.
pause
