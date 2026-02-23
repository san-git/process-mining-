import random
import uuid
from datetime import datetime, timedelta
from typing import List, Optional
from app.models.event_log import EventLog, EventType, BillType, Touchpoint

class EventGenerator:
    """Generate realistic event logs for billing journey"""
    
    def __init__(self, seed: Optional[int] = None):
        if seed:
            random.seed(seed)
    
    def generate_journey(self, 
                        case_id: str,
                        start_date: datetime,
                        touchpoint: Optional[Touchpoint] = None,
                        bill_type: Optional[BillType] = None) -> List[EventLog]:
        """Generate a complete customer journey"""
        events = []
        current_time = start_date
        
        # If not specified, randomly assign
        if not touchpoint:
            touchpoint = random.choice(list(Touchpoint))
        if not bill_type:
            bill_type = random.choice([BillType.ROAMING, BillType.REGULAR, BillType.MIXED])
        
        bill_amount = round(random.uniform(50, 500), 2)
        
        # 1. Generate Bill
        events.append(EventLog(
            case_id=case_id,
            event_id=str(uuid.uuid4()),
            event_type=EventType.GENERATE_BILL,
            timestamp=current_time,
            bill_type=bill_type,
            bill_amount=bill_amount,
            metadata={"generated_by": "system"}
        ))
        
        current_time += timedelta(minutes=random.randint(5, 30))
        
        # 2. Send Bill via touchpoint
        if touchpoint == Touchpoint.APP:
            events.append(EventLog(
                case_id=case_id,
                event_id=str(uuid.uuid4()),
                event_type=EventType.BILL_SENT_APP,
                timestamp=current_time,
                touchpoint=touchpoint,
                bill_type=bill_type,
                bill_amount=bill_amount
            ))
        elif touchpoint == Touchpoint.WEBSITE:
            events.append(EventLog(
                case_id=case_id,
                event_id=str(uuid.uuid4()),
                event_type=EventType.BILL_SENT_WEBSITE,
                timestamp=current_time,
                touchpoint=touchpoint,
                bill_type=bill_type,
                bill_amount=bill_amount
            ))
        else:
            events.append(EventLog(
                case_id=case_id,
                event_id=str(uuid.uuid4()),
                event_type=EventType.BILL_SENT_TEXT,
                timestamp=current_time,
                touchpoint=touchpoint,
                bill_type=bill_type,
                bill_amount=bill_amount
            ))
        
        current_time += timedelta(hours=random.randint(1, 48))
        
        # 3. Customer views bill (80% probability)
        if random.random() < 0.8:
            events.append(EventLog(
                case_id=case_id,
                event_id=str(uuid.uuid4()),
                event_type=EventType.BILL_VIEWED,
                timestamp=current_time,
                touchpoint=touchpoint,
                bill_type=bill_type,
                bill_amount=bill_amount
            ))
            
            current_time += timedelta(minutes=random.randint(5, 60))
            
            # 4. Check specific bill type (if roaming or regular)
            if bill_type == BillType.ROAMING:
                if random.random() < 0.7:  # 70% check roaming details
                    events.append(EventLog(
                        case_id=case_id,
                        event_id=str(uuid.uuid4()),
                        event_type=EventType.ROAMING_CHECKED,
                        timestamp=current_time,
                        touchpoint=touchpoint,
                        bill_type=bill_type,
                        bill_amount=bill_amount
                    ))
                    current_time += timedelta(minutes=random.randint(10, 120))
            elif bill_type == BillType.REGULAR:
                if random.random() < 0.5:  # 50% check regular details
                    events.append(EventLog(
                        case_id=case_id,
                        event_id=str(uuid.uuid4()),
                        event_type=EventType.REGULAR_CHECKED,
                        timestamp=current_time,
                        touchpoint=touchpoint,
                        bill_type=bill_type,
                        bill_amount=bill_amount
                    ))
                    current_time += timedelta(minutes=random.randint(5, 60))
            
            # 5. Customer actions (based on bill type and amount)
            action_probabilities = self._get_action_probabilities(bill_type, bill_amount)
            
            # Question asked
            if random.random() < action_probabilities['question']:
                events.append(EventLog(
                    case_id=case_id,
                    event_id=str(uuid.uuid4()),
                    event_type=EventType.QUESTION_ASKED,
                    timestamp=current_time,
                    touchpoint=touchpoint,
                    bill_type=bill_type,
                    bill_amount=bill_amount,
                    metadata={"channel": touchpoint.value}
                ))
                current_time += timedelta(hours=random.randint(1, 24))
                
                # Issue resolved after question
                events.append(EventLog(
                    case_id=case_id,
                    event_id=str(uuid.uuid4()),
                    event_type=EventType.ISSUE_RESOLVED,
                    timestamp=current_time,
                    touchpoint=touchpoint,
                    bill_type=bill_type,
                    metadata={"resolution_time_hours": (current_time - events[-1].timestamp).total_seconds() / 3600}
                ))
            
            # Complaint raised
            elif random.random() < action_probabilities['complaint']:
                events.append(EventLog(
                    case_id=case_id,
                    event_id=str(uuid.uuid4()),
                    event_type=EventType.COMPLAINT_RAISED,
                    timestamp=current_time,
                    touchpoint=touchpoint,
                    bill_type=bill_type,
                    bill_amount=bill_amount,
                    metadata={"severity": random.choice(["low", "medium", "high"])}
                ))
                current_time += timedelta(hours=random.randint(2, 48))
                
                # Issue resolved after complaint
                events.append(EventLog(
                    case_id=case_id,
                    event_id=str(uuid.uuid4()),
                    event_type=EventType.ISSUE_RESOLVED,
                    timestamp=current_time,
                    touchpoint=touchpoint,
                    bill_type=bill_type,
                    metadata={"resolution_time_hours": (current_time - events[-1].timestamp).total_seconds() / 3600}
                ))
            
            # Direct payment (no questions/complaints)
            else:
                if random.random() < 0.9:  # 90% pay directly
                    events.append(EventLog(
                        case_id=case_id,
                        event_id=str(uuid.uuid4()),
                        event_type=EventType.PAYMENT_INITIATED,
                        timestamp=current_time,
                        touchpoint=touchpoint,
                        bill_type=bill_type,
                        bill_amount=bill_amount,
                        metadata={"payment_method": random.choice(["card", "bank_transfer", "wallet"])}
                    ))
        
        # 6. Journey closed
        current_time += timedelta(hours=random.randint(1, 72))
        events.append(EventLog(
            case_id=case_id,
            event_id=str(uuid.uuid4()),
            event_type=EventType.JOURNEY_CLOSED,
            timestamp=current_time,
            touchpoint=touchpoint,
            bill_type=bill_type,
            metadata={"journey_duration_hours": (current_time - start_date).total_seconds() / 3600}
        ))
        
        return events
    
    def _get_action_probabilities(self, bill_type: BillType, bill_amount: float) -> dict:
        """Calculate action probabilities based on bill characteristics"""
        base_question = 0.15
        base_complaint = 0.10
        
        # Roaming bills have higher question/complaint rates
        if bill_type == BillType.ROAMING:
            base_question = 0.25
            base_complaint = 0.20
        
        # Higher bills increase complaint probability
        if bill_amount > 300:
            base_complaint += 0.15
        
        return {
            'question': base_question,
            'complaint': base_complaint,
            'payment': 1 - base_question - base_complaint
        }
    
    def generate_batch(self, 
                      num_cases: int = 1000,
                      start_date: Optional[datetime] = None,
                      days_back: int = 30) -> List[EventLog]:
        """Generate multiple customer journeys"""
        if not start_date:
            start_date = datetime.now() - timedelta(days=days_back)
        
        all_events = []
        
        for i in range(num_cases):
            case_id = f"CUST_{str(uuid.uuid4())[:8].upper()}"
            case_start = start_date + timedelta(
                days=random.randint(0, days_back),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            journey_events = self.generate_journey(case_id, case_start)
            all_events.extend(journey_events)
        
        # Sort by timestamp
        all_events.sort(key=lambda x: x.timestamp)
        return all_events
