# Process Mining Demo - Billing Journey

A comprehensive process mining demonstration application with Python backend and React frontend, showcasing how event logs can be mined to visualize customer billing journeys using Sankey diagrams.

## Architecture

- **Backend**: Python FastAPI (Railway hosting)
- **Frontend**: React + Vite (Vercel hosting)
- **Visualization**: Plotly.js Sankey diagrams
- **Event Logs**: Comprehensive synthetic data generation

## Features

- ✅ Comprehensive event log generation with realistic customer journeys
- ✅ Process mining algorithm to convert event logs to Sankey diagrams
- ✅ Interactive filtering by touchpoint and bill type
- ✅ Real-time statistics and analytics
- ✅ Event log viewer with pagination
- ✅ RESTful API with CORS support

## Local Development

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`

### Environment Variables

**Backend** (`backend/.env`):
```
PORT=8000
ALLOWED_ORIGINS=http://localhost:5173
```

**Frontend** (`frontend/.env`):
```
VITE_API_URL=http://localhost:8000
```

## Deployment

### Railway (Backend)

1. Connect your GitHub repo to Railway
2. Set root directory to `backend`
3. Railway will auto-detect Python and install dependencies
4. Set environment variable `ALLOWED_ORIGINS` to your Vercel URL
5. Deploy!

### Vercel (Frontend)

1. Connect your GitHub repo to Vercel
2. Set root directory to `frontend`
3. Set environment variable `VITE_API_URL` to your Railway backend URL
4. Deploy!

## API Endpoints

- `GET /` - API information
- `POST /api/generate-events?num_cases=1000&days_back=30` - Generate event logs
- `GET /api/journey?touchpoint=app&bill_type=roaming` - Get journey data
- `GET /api/events?limit=100&offset=0` - Get event logs
- `GET /api/stats` - Get statistics
- `DELETE /api/events` - Clear event logs

## Event Log Structure

Each event log contains:
- `case_id`: Unique customer/journey identifier
- `event_id`: Unique event identifier
- `event_type`: Type of event (generate_bill, bill_viewed, etc.)
- `timestamp`: When the event occurred
- `touchpoint`: Channel (app, website, text)
- `bill_type`: Type of bill (roaming, regular, mixed)
- `bill_amount`: Bill amount
- `metadata`: Additional event-specific data

## Journey Flow

1. **Generate Bill** → System generates bill
2. **Touchpoints** → Bill sent via App/Website/Text
3. **Review** → Customer views bill (may check roaming/regular details)
4. **Actions** → Customer asks question, complains, or pays
5. **Resolution** → Issues resolved or journey closed

## Project Structure

```
process-mining-/
├── backend/
│   ├── app/
│   │   ├── models/          # Data models
│   │   ├── services/        # Business logic
│   │   ├── api/             # API routes
│   │   └── main.py          # FastAPI app
│   ├── requirements.txt
│   ├── railway.json
│   └── Procfile
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── services/        # API client
│   │   └── App.jsx
│   ├── package.json
│   └── vercel.json
└── README.md
```
