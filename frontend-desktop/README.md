# Desktop Frontend - PyQt5 Application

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

### 4. Run Application

```bash
python main.py
```

## Features

- ✅ Native desktop UI with PyQt5
- ✅ Matplotlib charts and visualizations
- ✅ Drag & drop file upload
- ✅ Tabbed interface
- ✅ PDF report download
- ✅ Dataset history browser
- ✅ Cross-platform support

## Components

- **MainWindow** - Application container
- **LoginWidget** - Authentication screen
- **DashboardWidget** - Main dashboard with tabs
- **UploadWidget** - File upload interface
- **DataWidget** - Data display and charts
- **HistoryWidget** - Dataset history

## Technologies

- PyQt5 for UI
- Matplotlib for charts
- Requests for API calls
- Pandas for data handling

## Configuration

Backend API URL is configured in `services/api_client.py`:
```python
def __init__(self, base_url: str = "http://localhost:8000/api"):
```

Change this for production deployment.

## Building Executable

### Using PyInstaller

```bash
pip install pyinstaller

pyinstaller --onefile --windowed --name="ChemicalEquipmentVisualizer" main.py
```

Executable will be in `dist/` folder.

## System Requirements

- Python 3.8+
- Windows/Linux/macOS
- 4GB RAM minimum
- 100MB disk space
