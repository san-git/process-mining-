from fastapi import APIRouter, Query, HTTPException
from typing import Optional, List
from datetime import datetime, timedelta
from app.models.event_log import EventLog, Touchpoint, BillType
from app.models.journey import JourneyData
from app.services.event_generator import EventGenerator
from app.services.process_miner import ProcessMiner

router = APIRouter()
event_generator = EventGenerator(seed=42)  # Fixed seed for reproducibility
process_miner = ProcessMiner()

# In-memory storage (use database in production)
event_logs: List[EventLog] = []

@router.get("/")
async def root():
    return {
        "message": "Process Mining API",
        "version": "1.0.0",
        "endpoints": {
            "generate_events": "/api/generate-events",
            "get_journey": "/api/journey",
            "get_events": "/api/events",
            "stats": "/api/stats"
        }
    }

@router.post("/api/generate-events")
async def generate_events(
    num_cases: int = Query(1000, ge=1, le=10000),
    days_back: int = Query(30, ge=1, le=365)
):
    """Generate synthetic event logs"""
    global event_logs
    
    start_date = datetime.now() - timedelta(days=days_back)
    new_events = event_generator.generate_batch(
        num_cases=num_cases,
        start_date=start_date,
        days_back=days_back
    )
    
    event_logs.extend(new_events)
    event_logs.sort(key=lambda x: x.timestamp)
    
    return {
        "message": f"Generated {len(new_events)} events for {num_cases} cases",
        "total_events": len(event_logs),
        "total_cases": len(set(e.case_id for e in event_logs))
    }

@router.get("/api/journey", response_model=JourneyData)
async def get_journey(
    touchpoint: Optional[Touchpoint] = Query(None, description="Filter by touchpoint"),
    bill_type: Optional[BillType] = Query(None, description="Filter by bill type")
):
    """Get journey data for Sankey diagram"""
    if not event_logs:
        raise HTTPException(status_code=404, detail="No event logs available. Generate events first.")
    
    journey_data = process_miner.mine_process(
        event_logs,
        touchpoint_filter=touchpoint,
        bill_type_filter=bill_type
    )
    
    return journey_data

@router.get("/api/events")
async def get_events(
    case_id: Optional[str] = Query(None),
    touchpoint: Optional[Touchpoint] = Query(None),
    bill_type: Optional[BillType] = Query(None),
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0)
):
    """Get event logs with filtering"""
    filtered = event_logs
    
    if case_id:
        filtered = [e for e in filtered if e.case_id == case_id]
    if touchpoint:
        filtered = [e for e in filtered if e.touchpoint == touchpoint]
    if bill_type:
        filtered = [e for e in filtered if e.bill_type == bill_type]
    
    total = len(filtered)
    paginated = filtered[offset:offset + limit]
    
    return {
        "events": [e.dict() for e in paginated],
        "total": total,
        "limit": limit,
        "offset": offset
    }

@router.get("/api/stats")
async def get_stats():
    """Get overall statistics"""
    if not event_logs:
        return {"message": "No event logs available"}
    
    unique_cases = len(set(e.case_id for e in event_logs))
    touchpoints = {}
    bill_types = {}
    
    for event in event_logs:
        if event.touchpoint:
            touchpoints[event.touchpoint.value] = touchpoints.get(event.touchpoint.value, 0) + 1
        if event.bill_type:
            bill_types[event.bill_type.value] = bill_types.get(event.bill_type.value, 0) + 1
    
    timestamps = [e.timestamp for e in event_logs]
    
    return {
        "total_events": len(event_logs),
        "unique_cases": unique_cases,
        "date_range": {
            "start": min(timestamps).isoformat(),
            "end": max(timestamps).isoformat()
        },
        "touchpoint_distribution": touchpoints,
        "bill_type_distribution": bill_types
    }

@router.delete("/api/events")
async def clear_events():
    """Clear all event logs"""
    global event_logs
    count = len(event_logs)
    event_logs = []
    return {"message": f"Cleared {count} events"}
