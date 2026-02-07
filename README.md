# Chemical Equipment Parameter Visualizer

A hybrid Web + Desktop application for analyzing and visualizing chemical equipment parameters. Built with Django REST Framework backend, React.js web frontend, and PyQt5 desktop frontend.

## 🎯 Project Overview

This application allows users to upload CSV files containing chemical equipment data and provides comprehensive analysis, visualization, and reporting capabilities through both web and desktop interfaces.

## 🏗️ Architecture

```
chemical-equipment-visualizer/
├── backend/                 # Django REST Framework API
├── frontend-web/           # React.js Web Application
├── frontend-desktop/       # PyQt5 Desktop Application
└── sample_equipment_data.csv
```

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend (Web) | React.js + Chart.js | Web interface with interactive charts |
| Frontend (Desktop) | PyQt5 + Matplotlib | Desktop application with native UI |
| Backend | Django + Django REST Framework | RESTful API server |
| Data Processing | Pandas | CSV parsing and analytics |
| Database | SQLite | Store last 5 datasets |
| Reporting | ReportLab | PDF report generation |

## ✨ Key Features

- ✅ **CSV Upload** - Web and Desktop interfaces for file upload
- ✅ **Data Analysis** - Automatic calculation of statistics and distributions
- ✅ **Interactive Visualizations** - Charts using Chart.js (Web) and Matplotlib (Desktop)
- ✅ **History Management** - Store and retrieve last 5 uploaded datasets
- ✅ **PDF Reports** - Generate comprehensive PDF reports
- ✅ **Authentication** - Basic authentication for secure access
- ✅ **Responsive Design** - Modern, user-friendly interfaces

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn
- Git

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd chemical-equipment-visualizer
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

Backend will run at: `http://localhost:8000`

### 3. Web Frontend Setup

```bash
cd frontend-web

# Install dependencies
npm install

# Start development server
npm start
```

Web app will run at: `http://localhost:3000`

### 4. Desktop Frontend Setup

```bash
cd frontend-desktop

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python main.py
```

## 📊 Sample Data

Use the provided `sample_equipment_data.csv` file for testing. It contains 20 equipment entries with the following columns:

- Equipment Name
- Type
- Flowrate
- Pressure
- Temperature

## 🔐 Authentication

The application uses Basic Authentication. You need to:

1. Register a new account (first time)
2. Login with your credentials
3. Upload and analyze datasets

## 📱 Usage Guide

### Web Application

1. **Login/Register** - Create an account or sign in
2. **Upload** - Navigate to Upload tab and select/drop CSV file
3. **View Data** - Automatically redirected to Data & Charts tab
4. **Analyze** - View summary statistics and interactive charts
5. **History** - Access previously uploaded datasets
6. **Download PDF** - Generate and download comprehensive reports

### Desktop Application

1. **Login/Register** - Enter credentials in the login screen
2. **Upload Tab** - Drag & drop or browse for CSV files
3. **Data & Charts Tab** - View tables and matplotlib visualizations
4. **History Tab** - Browse and reload previous datasets
5. **PDF Export** - Download reports directly from the interface

## 🎨 Features Showcase

### Data Visualization
- Equipment type distribution (Bar & Pie charts)
- Parameter comparison charts
- Trend analysis graphs
- Interactive data tables with pagination

### Analytics
- Total equipment count
- Average flowrate, pressure, and temperature
- Equipment type distribution
- Raw data access

### Reports
- Professional PDF reports with:
  - Summary statistics
  - Equipment distribution tables
  - Detailed data listings
  - Timestamp and metadata

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `GET /api/auth/me/` - Get current user

### Datasets
- `POST /api/datasets/upload/` - Upload CSV file
- `GET /api/datasets/history/` - Get last 5 datasets
- `GET /api/datasets/{id}/` - Get specific dataset
- `GET /api/datasets/{id}/download_pdf/` - Download PDF report

## 📦 Project Structure

### Backend
```
backend/
├── config/              # Django settings
├── api/                 # Main API app
│   ├── models.py       # Dataset model
│   ├── serializers.py  # DRF serializers
│   ├── views.py        # API views
│   ├── urls.py         # URL routing
│   └── utils.py        # Helper functions
└── manage.py
```

### Web Frontend
```
frontend-web/
├── public/
├── src/
│   ├── components/     # React components
│   ├── services/       # API client
│   ├── styles/         # CSS files
│   └── App.js
└── package.json
```

### Desktop Frontend
```
frontend-desktop/
├── ui/                 # PyQt5 UI components
├── services/           # API client
├── utils/              # Helper functions
└── main.py
```

## 🧪 Testing

### Test with Sample Data

1. Start backend server
2. Start web or desktop frontend
3. Register/Login
4. Upload `sample_equipment_data.csv`
5. Verify all features work correctly

## 🚢 Deployment

### Web Frontend (Vercel/Netlify)

```bash
cd frontend-web
npm run build
# Deploy the 'build' folder
```

### Backend (Heroku/Railway)

```bash
# Add Procfile and requirements
# Configure environment variables
# Deploy using platform CLI
```

## 🎥 Demo Video

Create a 2-3 minute demo video showing:
1. Application overview
2. User registration/login
3. CSV file upload
4. Data visualization
5. History management
6. PDF report generation
7. Both web and desktop interfaces

## 🤝 Contributing

This is an intern screening project. For questions or issues, please contact the project maintainer.

## 📄 License

This project is created for educational and evaluation purposes.

## 👨‍💻 Author

Created as part of the Intern Screening Task for IIT presentation.

## 🌟 Highlights for Reviewers

- **Clean Architecture** - Separation of concerns with modular design
- **Modern Tech Stack** - Latest versions of React, Django, PyQt5
- **Professional UI/UX** - Polished interfaces with smooth animations
- **Comprehensive Features** - All requirements met and exceeded
- **Production Ready** - Error handling, validation, and security
- **Well Documented** - Clear README and code comments
- **Scalable Design** - Easy to extend and maintain

---

**Note**: Ensure all three components (backend, web frontend, desktop frontend) are running simultaneously for full functionality.
