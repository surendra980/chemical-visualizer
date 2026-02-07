# Web Frontend - React.js Application

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Start Development Server

```bash
npm start
```

Application will run at: `http://localhost:3000`

### 3. Build for Production

```bash
npm run build
```

## Features

- ✅ Modern React with Hooks
- ✅ Beautiful gradient UI design
- ✅ Interactive charts with Chart.js
- ✅ Drag & drop file upload
- ✅ Responsive design
- ✅ Real-time data visualization
- ✅ PDF report download
- ✅ Dataset history management

## Components

- **Login** - User authentication
- **Dashboard** - Main application container
- **FileUpload** - CSV file upload with drag & drop
- **DataTable** - Paginated data display
- **Charts** - Multiple chart visualizations
- **History** - Dataset history browser

## Technologies

- React 18
- Chart.js 4
- Axios for API calls
- CSS3 with gradients and animations

## Configuration

Backend API URL is configured in `src/services/api.js`:
```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

Change this for production deployment.

## Deployment

### Vercel
```bash
npm run build
vercel --prod
```

### Netlify
```bash
npm run build
netlify deploy --prod --dir=build
```
