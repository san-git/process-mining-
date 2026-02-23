from typing import List, Dict, Optional
from collections import defaultdict
from app.models.event_log import EventLog, Touchpoint, BillType
from app.models.journey import JourneyData, Flow

class ProcessMiner:
    """Convert event logs to Sankey diagram data"""
    
    # Node mapping
    NODE_MAP = {
        "generate_bill": "Generate Bill",
        "bill_sent_app": "App",
        "bill_sent_website": "Website",
        "bill_sent_text": "Text",
        "bill_viewed": "Review Bill",
        "roaming_checked": "Check Roaming",
        "regular_checked": "Check Regular",
        "question_asked": "Ask Question",
        "complaint_raised": "Complain",
        "payment_initiated": "Pay Bill",
        "issue_resolved": "Resolve Issue",
        "journey_closed": "Close Journey"
    }
    
    def __init__(self):
        self.nodes = list(self.NODE_MAP.values())
        self.node_to_index = {node: idx for idx, node in enumerate(self.nodes)}
    
    def mine_process(self, 
                    events: List[EventLog],
                    touchpoint_filter: Optional[Touchpoint] = None,
                    bill_type_filter: Optional[BillType] = None) -> JourneyData:
        """Mine process from event logs"""
        
        # Filter events
        filtered_events = self._filter_events(events, touchpoint_filter, bill_type_filter)
        
        # Group by case
        cases = self._group_by_case(filtered_events)
        
        # Build flow graph
        flows = self._build_flows(cases)
        
        # Convert to Sankey format
        source_indices = []
        target_indices = []
        values = []
        flow_objects = []
        
        for flow_key, count in flows.items():
            source_label, target_label = flow_key
            source_idx = self.node_to_index.get(source_label)
            target_idx = self.node_to_index.get(target_label)
            
            if source_idx is not None and target_idx is not None:
                source_indices.append(source_idx)
                target_indices.append(target_idx)
                values.append(count)
                flow_objects.append(Flow(
                    source=source_idx,
                    target=target_idx,
                    value=count,
                    source_label=source_label,
                    target_label=target_label
                ))
        
        total_volume = sum(values)
        unique_cases = len(cases)
        
        # Get date range
        if filtered_events:
            timestamps = [e.timestamp for e in filtered_events]
            date_range = {
                "start": min(timestamps).isoformat(),
                "end": max(timestamps).isoformat()
            }
        else:
            date_range = None
        
        return JourneyData(
            nodes=self.nodes,
            source=source_indices,
            target=target_indices,
            value=values,
            flows=flow_objects,
            total_volume=total_volume,
            unique_cases=unique_cases,
            date_range=date_range
        )
    
    def _filter_events(self, 
                      events: List[EventLog],
                      touchpoint: Optional[Touchpoint],
                      bill_type: Optional[BillType]) -> List[EventLog]:
        """Filter events by touchpoint and bill type"""
        filtered = events
        
        if touchpoint:
            filtered = [e for e in filtered if e.touchpoint == touchpoint]
        
        if bill_type:
            filtered = [e for e in filtered if e.bill_type == bill_type]
        
        return filtered
    
    def _group_by_case(self, events: List[EventLog]) -> Dict[str, List[EventLog]]:
        """Group events by case_id"""
        cases = defaultdict(list)
        for event in events:
            cases[event.case_id].append(event)
        
        # Sort events within each case by timestamp
        for case_id in cases:
            cases[case_id].sort(key=lambda x: x.timestamp)
        
        return dict(cases)
    
    def _build_flows(self, cases: Dict[str, List[EventLog]]) -> Dict[tuple, int]:
        """Build flow graph from case sequences"""
        flows = defaultdict(int)
        
        for case_id, case_events in cases.items():
            # Map events to nodes
            node_sequence = []
            for event in case_events:
                node_label = self.NODE_MAP.get(event.event_type.value)
                if node_label:
                    node_sequence.append(node_label)
            
            # Create flows between consecutive nodes
            for i in range(len(node_sequence) - 1):
                source = node_sequence[i]
                target = node_sequence[i + 1]
                flows[(source, target)] += 1
        
        return flows
