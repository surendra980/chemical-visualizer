# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Setup (One-time)

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Create virtual environments
- Install all dependencies
- Setup database

### Step 2: Start Backend

```bash
cd backend
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate # Linux/Mac

python manage.py runserver
```

Keep this terminal open. Backend runs at `http://localhost:8000`

### Step 3: Start Web Frontend

Open a new terminal:

```bash
cd frontend-web
npm start
```

Web app opens automatically at `http://localhost:3000`

### Step 4: Use the Application

1. **Register** - Create a new account
2. **Upload** - Drop the `sample_equipment_data.csv` file
3. **Analyze** - View charts and statistics
4. **Download** - Generate PDF reports

### Step 5: Try Desktop App (Optional)

Open another terminal:

```bash
cd frontend-desktop
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate # Linux/Mac

python main.py
```

## 🎯 Test Credentials

For quick testing, create an account:
- Username: `testuser`
- Password: `test123`

## 📁 Sample Data

Use `sample_equipment_data.csv` in the root directory for testing.

## ❓ Troubleshooting

### Backend won't start
- Check Python version: `python --version` (need 3.8+)
- Reinstall dependencies: `pip install -r requirements.txt`
- Run migrations: `python manage.py migrate`

### Web frontend won't start
- Check Node version: `node --version` (need 16+)
- Clear cache: `npm cache clean --force`
- Reinstall: `rm -rf node_modules && npm install`

### Desktop app won't start
- Check PyQt5 installation: `pip install PyQt5`
- Try: `pip install --upgrade PyQt5`

### CORS errors
- Ensure backend is running
- Check `CORS_ALLOW_ALL_ORIGINS = True` in settings.py

### Authentication fails
- Clear browser cache
- Check credentials
- Verify backend is running

## 🎥 Demo Video Checklist

- [ ] Show registration/login
- [ ] Upload CSV file
- [ ] Display charts and data
- [ ] Show history feature
- [ ] Download PDF report
- [ ] Demo desktop app
- [ ] Highlight key features

## 📞 Support

For issues or questions, check:
1. README.md - Comprehensive documentation
2. DEMO_GUIDE.md - Presentation tips
3. Individual README files in each folder

---

**Ready to impress the IIT presenters! 🌟**
