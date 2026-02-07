#!/bin/bash

echo "========================================"
echo "Chemical Equipment Visualizer Setup"
echo "========================================"
echo ""

echo "[1/3] Setting up Backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
deactivate
echo "Backend setup complete!"
echo ""

echo "[2/3] Setting up Web Frontend..."
cd ../frontend-web
npm install
echo "Web frontend setup complete!"
echo ""

echo "[3/3] Setting up Desktop Frontend..."
cd ../frontend-desktop
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
echo "Desktop frontend setup complete!"
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo "1. Backend: cd backend && source venv/bin/activate && python manage.py runserver"
echo "2. Web: cd frontend-web && npm start"
echo "3. Desktop: cd frontend-desktop && source venv/bin/activate && python main.py"
echo ""
