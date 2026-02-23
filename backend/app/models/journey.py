from pydantic import BaseModel
from typing import List, Optional

class Flow(BaseModel):
    source: int
    target: int
    value: int
    source_label: str
    target_label: str

class JourneyData(BaseModel):
    nodes: List[str]
    source: List[int]
    target: List[int]
    value: List[int]
    flows: List[Flow]
    total_volume: int
    unique_cases: int
    date_range: Optional[dict] = None
