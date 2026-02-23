from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Literal
from enum import Enum

class EventType(str, Enum):
    GENERATE_BILL = "generate_bill"
    BILL_SENT_APP = "bill_sent_app"
    BILL_SENT_WEBSITE = "bill_sent_website"
    BILL_SENT_TEXT = "bill_sent_text"
    BILL_VIEWED = "bill_viewed"
    ROAMING_CHECKED = "roaming_checked"
    REGULAR_CHECKED = "regular_checked"
    QUESTION_ASKED = "question_asked"
    COMPLAINT_RAISED = "complaint_raised"
    PAYMENT_INITIATED = "payment_initiated"
    ISSUE_RESOLVED = "issue_resolved"
    JOURNEY_CLOSED = "journey_closed"

class BillType(str, Enum):
    ROAMING = "roaming"
    REGULAR = "regular"
    MIXED = "mixed"

class Touchpoint(str, Enum):
    APP = "app"
    WEBSITE = "website"
    TEXT = "text"

class EventLog(BaseModel):
    case_id: str  # Customer ID or journey ID
    event_id: str
    event_type: EventType
    timestamp: datetime
    touchpoint: Optional[Touchpoint] = None
    bill_type: Optional[BillType] = None
    bill_amount: Optional[float] = None
    metadata: Optional[dict] = None

class EventLogCreate(BaseModel):
    case_id: str
    event_type: EventType
    timestamp: Optional[datetime] = None
    touchpoint: Optional[Touchpoint] = None
    bill_type: Optional[BillType] = None
    bill_amount: Optional[float] = None
    metadata: Optional[dict] = None
