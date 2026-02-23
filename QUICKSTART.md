# Quick Start Guide

## Prerequisites

- Python 3.8+ installed
- Node.js 16+ and npm installed
- Two terminal windows/tabs

## Step-by-Step Setup

### 1. Start the Backend (Terminal 1)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload
```

The backend will start on `http://localhost:8000`

You can verify it's working by visiting: `http://localhost:8000` in your browser (should show API info)

### 2. Start the Frontend (Terminal 2)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

The frontend will start on `http://localhost:5173`

### 3. Use the Application

1. Open your browser and go to `http://localhost:5173`
2. Click the "Generate Events" button to create synthetic event logs
3. Wait for the generation to complete
4. The Sankey diagram will automatically appear showing the billing journey
5. Use the filters to explore different touchpoints and bill types
6. Click "Show Event Logs" to view the raw event data

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Kill process on port 8000 (macOS/Linux)
lsof -ti:8000 | xargs kill -9

# Or change port in backend/app/main.py
```

**Module not found errors:**
```bash
# Make sure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Port already in use:**
```bash
# Kill process on port 5173 (macOS/Linux)
lsof -ti:5173 | xargs kill -9
```

**npm install fails:**
```bash
# Clear cache and retry
npm cache clean --force
npm install
```

**API connection errors:**
- Make sure backend is running on port 8000
- Check browser console for CORS errors
- Verify `VITE_API_URL` in frontend/.env (optional, defaults to localhost:8000)

## Testing the API

You can test the backend API directly:

```bash
# Generate events
curl -X POST "http://localhost:8000/api/generate-events?num_cases=100&days_back=30"

# Get journey data
curl "http://localhost:8000/api/journey"

# Get statistics
curl "http://localhost:8000/api/stats"
```

## Production Build

### Backend
```bash
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm run build
# Output will be in frontend/dist/
```
