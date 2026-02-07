# Troubleshooting Guide

## 🔧 Common Issues and Solutions

### Backend Issues

#### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution:**
```bash
# Make sure virtual environment is activated
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: "django.db.utils.OperationalError: no such table"
**Solution:**
```bash
# Run migrations
python manage.py migrate

# If still fails, delete db.sqlite3 and run again
del db.sqlite3  # Windows
rm db.sqlite3   # Linux/Mac
python manage.py migrate
```

#### Issue: "Port 8000 is already in use"
**Solution:**
```bash
# Windows - Find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9

# Or use different port
python manage.py runserver 8001
```

#### Issue: "CORS error when accessing API"
**Solution:**
Check `backend/config/settings.py`:
```python
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True
```

Make sure `corsheaders` is in INSTALLED_APPS and MIDDLEWARE.

#### Issue: "Authentication credentials were not provided"
**Solution:**
- Ensure you're logged in
- Check browser console for auth headers
- Clear browser cache and cookies
- Try logging in again

### Web Frontend Issues

#### Issue: "npm: command not found"
**Solution:**
```bash
# Install Node.js from https://nodejs.org/
# Verify installation
node --version
npm --version
```

#### Issue: "npm install fails"
**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and package-lock.json
rm -rf node_modules package-lock.json  # Linux/Mac
rmdir /s node_modules & del package-lock.json  # Windows

# Reinstall
npm install
```

#### Issue: "Port 3000 is already in use"
**Solution:**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9

# Or set different port
# Create .env file in frontend-web:
PORT=3001
```

#### Issue: "Module not found: Can't resolve 'chart.js'"
**Solution:**
```bash
cd frontend-web
npm install chart.js react-chartjs-2
```

#### Issue: "Network Error when uploading file"
**Solution:**
- Check if backend is running
- Verify API URL in `src/services/api.js`
- Check browser console for errors
- Ensure CORS is configured

#### Issue: "Charts not displaying"
**Solution:**
- Check browser console for errors
- Verify Chart.js is installed
- Ensure data format is correct
- Try refreshing the page

### Desktop App Issues

#### Issue: "ModuleNotFoundError: No module named 'PyQt5'"
**Solution:**
```bash
cd frontend-desktop
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install PyQt5
# If fails, try:
pip install PyQt5 --no-cache-dir
```

#### Issue: "ImportError: DLL load failed" (Windows)
**Solution:**
```bash
# Install Visual C++ Redistributable
# Download from Microsoft website

# Or try:
pip uninstall PyQt5
pip install PyQt5==5.15.9
```

#### Issue: "matplotlib not displaying charts"
**Solution:**
```bash
pip install matplotlib
# If using virtual environment, ensure it's activated

# Try different backend
import matplotlib
matplotlib.use('Qt5Agg')
```

#### Issue: "Application window doesn't open"
**Solution:**
- Check Python version (need 3.8+)
- Verify all dependencies installed
- Check terminal for error messages
- Try running with: `python -u main.py`

#### Issue: "API connection failed"
**Solution:**
- Ensure backend is running
- Check API URL in `services/api_client.py`
- Verify network connectivity
- Check firewall settings

### File Upload Issues

#### Issue: "Invalid CSV format"
**Solution:**
- Ensure CSV has required columns:
  - Equipment Name
  - Type
  - Flowrate
  - Pressure
  - Temperature
- Check for proper CSV formatting
- No extra commas or quotes
- Use sample_equipment_data.csv as reference

#### Issue: "File too large"
**Solution:**
- Django default: 2.5MB
- Increase in `settings.py`:
```python
DATA_UPLOAD_MAX_MEMORY_SIZE = 10485760  # 10MB
```

#### Issue: "Upload button disabled"
**Solution:**
- Ensure file is selected
- Check file extension is .csv
- Verify file is not empty
- Try selecting file again

### PDF Generation Issues

#### Issue: "PDF download fails"
**Solution:**
```bash
# Ensure reportlab is installed
pip install reportlab Pillow

# Check media folder exists
mkdir media  # in backend folder
```

#### Issue: "PDF is blank or corrupted"
**Solution:**
- Check dataset has data
- Verify reportlab version
- Try regenerating PDF
- Check backend logs for errors

### Authentication Issues

#### Issue: "Login fails with correct credentials"
**Solution:**
- Clear browser cache and cookies
- Check backend logs
- Verify user exists in database
- Try registering new account

#### Issue: "Session expires immediately"
**Solution:**
Check `settings.py`:
```python
SESSION_COOKIE_AGE = 86400  # 24 hours
SESSION_SAVE_EVERY_REQUEST = True
```

#### Issue: "Can't register new user"
**Solution:**
- Check username doesn't exist
- Verify password meets requirements
- Check backend logs
- Ensure database is writable

### Database Issues

#### Issue: "Database is locked"
**Solution:**
```bash
# Close all connections
# Delete db.sqlite3
# Run migrations again
python manage.py migrate
```

#### Issue: "Data not persisting"
**Solution:**
- Check database file permissions
- Verify migrations are applied
- Check for transaction errors
- Review backend logs

### Performance Issues

#### Issue: "Slow chart rendering"
**Solution:**
- Reduce data points displayed
- Use pagination
- Optimize chart options
- Check browser performance

#### Issue: "Slow API responses"
**Solution:**
- Check database queries
- Add database indexes
- Use pagination
- Enable caching

### Setup Script Issues

#### Issue: "setup.bat fails on Windows"
**Solution:**
```bash
# Run commands manually:
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
```

#### Issue: "setup.sh permission denied"
**Solution:**
```bash
chmod +x setup.sh
./setup.sh
```

## 🔍 Debugging Tips

### Backend Debugging
```python
# Add print statements
print(f"Debug: {variable}")

# Use Django debug toolbar
pip install django-debug-toolbar

# Check logs
python manage.py runserver --verbosity 3
```

### Frontend Debugging
```javascript
// Browser console
console.log('Debug:', variable);

// React DevTools
// Install browser extension

// Network tab
// Check API requests/responses
```

### Desktop App Debugging
```python
# Print to console
print(f"Debug: {variable}")

# Try/except blocks
try:
    # code
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
```

## 📊 Verification Commands

### Check Installations
```bash
# Python
python --version  # Should be 3.8+

# Node.js
node --version    # Should be 16+
npm --version

# Django
python -m django --version

# React
npm list react

# PyQt5
python -c "import PyQt5; print(PyQt5.__version__)"
```

### Test API Endpoints
```bash
# Using curl
curl http://localhost:8000/api/auth/register/ -X POST -H "Content-Type: application/json" -d '{"username":"test","password":"test123"}'

# Using browser
# Navigate to http://localhost:8000/admin
```

### Check Ports
```bash
# Windows
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Linux/Mac
lsof -i :8000
lsof -i :3000
```

## 🆘 Getting Help

### Check Documentation
1. README.md - Main documentation
2. QUICKSTART.md - Setup guide
3. Component READMEs - Specific guides

### Review Code
1. Check error messages carefully
2. Review recent changes
3. Compare with working version
4. Check file paths

### Online Resources
- Django docs: https://docs.djangoproject.com/
- React docs: https://react.dev/
- PyQt5 docs: https://www.riverbankcomputing.com/static/Docs/PyQt5/

### Last Resort
1. Delete everything
2. Clone fresh from GitHub
3. Run setup script
4. Test again

## ✅ Health Check Script

Create `health_check.py` in root:
```python
import sys
import subprocess

def check_python():
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version OK")
        return True
    print("❌ Python version too old")
    return False

def check_node():
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        print(f"✅ Node.js installed: {result.stdout.strip()}")
        return True
    except:
        print("❌ Node.js not found")
        return False

def check_backend():
    try:
        import django
        print(f"✅ Django installed: {django.__version__}")
        return True
    except:
        print("❌ Django not installed")
        return False

def check_frontend():
    import os
    if os.path.exists('frontend-web/node_modules'):
        print("✅ Frontend dependencies installed")
        return True
    print("❌ Frontend dependencies missing")
    return False

if __name__ == '__main__':
    print("🔍 Health Check\n")
    checks = [
        check_python(),
        check_node(),
        check_backend(),
        check_frontend()
    ]
    
    if all(checks):
        print("\n✅ All checks passed!")
    else:
        print("\n❌ Some checks failed. See above.")
```

Run with: `python health_check.py`

## 🎯 Quick Fixes

### Reset Everything
```bash
# Backend
cd backend
rm -rf venv db.sqlite3
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate

# Frontend
cd frontend-web
rm -rf node_modules package-lock.json
npm install

# Desktop
cd frontend-desktop
rm -rf venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Fresh Start
```bash
# Clone repository
git clone <repo-url>
cd chemical-equipment-visualizer

# Run setup
setup.bat  # Windows
./setup.sh # Linux/Mac

# Start services
# Terminal 1: Backend
cd backend && venv\Scripts\activate && python manage.py runserver

# Terminal 2: Web
cd frontend-web && npm start

# Terminal 3: Desktop
cd frontend-desktop && venv\Scripts\activate && python main.py
```

---

**If all else fails, start fresh with the setup script! 🔄**
