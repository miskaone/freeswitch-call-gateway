from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Any
from app.models.call import CallDirection, CallStatus

class CallCreate(BaseModel):
    from_number: str
    to_number: str
    direction: CallDirection

class CallEventCreate(BaseModel):
    event_type: str
    payload: Optional[dict[str, Any]] = None

class CallEventResponse(BaseModel):
    id: str
    call_id: str
    event_type: str
    payload: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class CallResponse(BaseModel):
    id: str
    tenant_id: str
    direction: CallDirection
    from_number: str
    to_number: str
    status: CallStatus
    started_at: datetime
    ended_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class CallDetailResponse(CallResponse):
    events: list[CallEventResponse] = []

class CallListResponse(BaseModel):
    items: list[CallResponse]
    total: int
    limit: int
    offset: int
