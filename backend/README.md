# Backend - Django REST Framework API

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 6. Start Development Server

```bash
python manage.py runserver
```

Server will run at: `http://localhost:8000`

## API Documentation

### Authentication Endpoints

#### Register User
```
POST /api/auth/register/
Content-Type: application/json

{
    "username": "testuser",
    "password": "testpass123",
    "email": "test@example.com"
}
```

#### Login User
```
POST /api/auth/login/
Authorization: Basic <base64(username:password)>
Content-Type: application/json

{
    "username": "testuser",
    "password": "testpass123"
}
```

#### Get Current User
```
GET /api/auth/me/
Authorization: Basic <base64(username:password)>
```

### Dataset Endpoints

#### Upload CSV
```
POST /api/datasets/upload/
Authorization: Basic <base64(username:password)>
Content-Type: multipart/form-data

file: <csv_file>
```

#### Get History
```
GET /api/datasets/history/
Authorization: Basic <base64(username:password)>
```

#### Get Dataset Details
```
GET /api/datasets/{id}/
Authorization: Basic <base64(username:password)>
```

#### Download PDF Report
```
GET /api/datasets/{id}/download_pdf/
Authorization: Basic <base64(username:password)>
```

## Admin Panel

Access at: `http://localhost:8000/admin`

Use superuser credentials to manage:
- Users
- Datasets
- View uploaded data

## Database

SQLite database (`db.sqlite3`) stores:
- User accounts
- Last 5 datasets per user
- Equipment data and statistics

## Features

- ✅ User authentication with Basic Auth
- ✅ CSV file parsing with Pandas
- ✅ Automatic data analysis
- ✅ Dataset history (last 5)
- ✅ PDF report generation
- ✅ CORS enabled for frontend access
- ✅ RESTful API design
