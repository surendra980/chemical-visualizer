# Deployment Guide

## 🌐 Web Frontend Deployment

### Option 1: Vercel (Recommended)

1. **Install Vercel CLI**
```bash
npm install -g vercel
```

2. **Build and Deploy**
```bash
cd frontend-web
npm run build
vercel --prod
```

3. **Configure Environment**
- Set `REACT_APP_API_URL` to your backend URL
- Update `src/services/api.js` with production API URL

### Option 2: Netlify

1. **Install Netlify CLI**
```bash
npm install -g netlify-cli
```

2. **Build and Deploy**
```bash
cd frontend-web
npm run build
netlify deploy --prod --dir=build
```

3. **Configure**
- Add `_redirects` file in public folder:
```
/*    /index.html   200
```

### Option 3: GitHub Pages

1. **Install gh-pages**
```bash
npm install --save-dev gh-pages
```

2. **Add to package.json**
```json
"homepage": "https://yourusername.github.io/chemical-equipment-visualizer",
"scripts": {
  "predeploy": "npm run build",
  "deploy": "gh-pages -d build"
}
```

3. **Deploy**
```bash
npm run deploy
```

## 🖥️ Backend Deployment

### Option 1: Railway (Recommended)

1. **Create railway.json**
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python manage.py migrate && gunicorn config.wsgi:application",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

2. **Add to requirements.txt**
```
gunicorn==21.2.0
whitenoise==6.6.0
```

3. **Update settings.py**
```python
import os

DEBUG = os.environ.get('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '*').split(',')

# Add whitenoise
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    # ... rest
]
```

4. **Deploy**
```bash
railway login
railway init
railway up
```

### Option 2: Heroku

1. **Create Procfile**
```
web: gunicorn config.wsgi:application --log-file -
release: python manage.py migrate
```

2. **Create runtime.txt**
```
python-3.11.0
```

3. **Deploy**
```bash
heroku login
heroku create chemical-equipment-api
git push heroku main
```

### Option 3: PythonAnywhere

1. **Upload code**
```bash
git clone <your-repo> /home/yourusername/chemical-equipment-visualizer
```

2. **Create virtual environment**
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
pip install -r requirements.txt
```

3. **Configure WSGI**
- Edit WSGI configuration file
- Point to your Django project

4. **Setup static files**
```bash
python manage.py collectstatic
```

## 🗄️ Database Options

### Development: SQLite (Current)
- Already configured
- Good for testing
- Not recommended for production

### Production: PostgreSQL

1. **Install psycopg2**
```bash
pip install psycopg2-binary
```

2. **Update settings.py**
```python
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3',
        conn_max_age=600
    )
}
```

3. **Set DATABASE_URL environment variable**
```
DATABASE_URL=postgresql://user:password@host:5432/dbname
```

## 🔐 Environment Variables

### Backend (.env)
```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=your-database-url
CORS_ALLOWED_ORIGINS=https://yourfrontend.com
```

### Frontend (.env)
```
REACT_APP_API_URL=https://your-backend-url.com/api
```

## 📦 Desktop App Distribution

### Windows Executable

1. **Install PyInstaller**
```bash
pip install pyinstaller
```

2. **Create executable**
```bash
cd frontend-desktop
pyinstaller --onefile --windowed --name="ChemicalEquipmentVisualizer" --icon=icon.ico main.py
```

3. **Distribute**
- Executable in `dist/` folder
- Create installer with NSIS or Inno Setup

### macOS App

1. **Create .app bundle**
```bash
pyinstaller --onefile --windowed --name="ChemicalEquipmentVisualizer" main.py
```

2. **Sign and notarize** (for distribution)
```bash
codesign --deep --force --verify --verbose --sign "Developer ID" ChemicalEquipmentVisualizer.app
```

### Linux AppImage

1. **Use PyInstaller**
```bash
pyinstaller --onefile main.py
```

2. **Create AppImage**
- Use appimagetool
- Package with dependencies

## 🚀 Production Checklist

### Security
- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS
- [ ] Use HTTPS
- [ ] Enable CSRF protection
- [ ] Set secure cookie flags
- [ ] Configure CORS properly

### Performance
- [ ] Enable caching
- [ ] Compress static files
- [ ] Use CDN for static assets
- [ ] Optimize database queries
- [ ] Set up monitoring

### Database
- [ ] Use PostgreSQL or MySQL
- [ ] Set up backups
- [ ] Configure connection pooling
- [ ] Run migrations

### Static Files
- [ ] Run collectstatic
- [ ] Configure WhiteNoise or CDN
- [ ] Compress and minify

### Monitoring
- [ ] Set up error tracking (Sentry)
- [ ] Configure logging
- [ ] Set up uptime monitoring
- [ ] Analytics (optional)

## 🔧 Configuration Examples

### Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/staticfiles/;
    }

    location /media/ {
        alias /path/to/media/;
    }
}
```

### Docker Compose (Optional)
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - DATABASE_URL=postgresql://user:pass@db:5432/dbname
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=chemical_equipment
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  frontend:
    build: ./frontend-web
    ports:
      - "3000:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

## 📊 Monitoring Setup

### Backend Monitoring
```python
# settings.py
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0,
)
```

### Frontend Monitoring
```javascript
// index.js
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "your-sentry-dsn",
  integrations: [new Sentry.BrowserTracing()],
  tracesSampleRate: 1.0,
});
```

## 🎯 Quick Deploy Commands

### Full Stack on Railway
```bash
# Backend
cd backend
railway login
railway init
railway up

# Frontend
cd ../frontend-web
npm run build
vercel --prod
```

### Update Production
```bash
# Backend
git push railway main

# Frontend
cd frontend-web
npm run build
vercel --prod
```

## 📞 Support

For deployment issues:
1. Check service logs
2. Verify environment variables
3. Test API endpoints
4. Check CORS configuration
5. Verify database connection

---

**Your application is now ready for production deployment! 🚀**
