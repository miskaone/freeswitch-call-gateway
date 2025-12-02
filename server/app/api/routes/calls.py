from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.dependencies.tenants import get_current_tenant
from app.models import Tenant, CallStatus
from app.schemas.call import (
    CallCreate, CallResponse, CallDetailResponse,
    CallListResponse, CallEventCreate, CallEventResponse
)
from app.services import call_service

router = APIRouter(prefix="/calls", tags=["calls"])

@router.post("", response_model=CallResponse, status_code=201)
async def create_call(
    call_data: CallCreate,
    tenant: Tenant = Depends(get_current_tenant),
    db: AsyncSession = Depends(get_db)
):
    call = await call_service.create_call(db, tenant, call_data)
    return call

@router.post("/{call_id}/events", response_model=CallEventResponse, status_code=201)
async def add_event(
    call_id: str,
    event_data: CallEventCreate,
    tenant: Tenant = Depends(get_current_tenant),
    db: AsyncSession = Depends(get_db)
):
    call = await call_service.get_call_by_id(db, tenant, call_id)
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")

    event = await call_service.add_call_event(db, call, event_data)
    return event

@router.get("", response_model=CallListResponse)
async def list_calls(
    status: CallStatus | None = Query(None),
    start_date: datetime | None = Query(None),
    end_date: datetime | None = Query(None),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    tenant: Tenant = Depends(get_current_tenant),
    db: AsyncSession = Depends(get_db)
):
    calls, total = await call_service.list_calls(
        db, tenant, status, start_date, end_date, limit, offset
    )
    return CallListResponse(items=calls, total=total, limit=limit, offset=offset)

@router.get("/{call_id}", response_model=CallDetailResponse)
async def get_call(
    call_id: str,
    tenant: Tenant = Depends(get_current_tenant),
    db: AsyncSession = Depends(get_db)
):
    call = await call_service.get_call_by_id(db, tenant, call_id)
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    return call
