import json
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from app.models import Call, CallEvent, CallStatus, Tenant
from app.schemas.call import CallCreate, CallEventCreate

EVENT_TO_STATUS = {
    "created": CallStatus.PENDING,
    "initiating": CallStatus.INITIATING,
    "ringing": CallStatus.RINGING,
    "answered": CallStatus.ACTIVE,
    "bridged": CallStatus.ACTIVE,
    "held": CallStatus.ACTIVE,
    "unheld": CallStatus.ACTIVE,
    "transferred": CallStatus.ACTIVE,
    "hung_up": CallStatus.COMPLETED,
    "failed": CallStatus.FAILED,
}

async def create_call(db: AsyncSession, tenant: Tenant, call_data: CallCreate) -> Call:
    call = Call(
        tenant_id=tenant.id,
        direction=call_data.direction,
        from_number=call_data.from_number,
        to_number=call_data.to_number,
        status=CallStatus.PENDING
    )
    db.add(call)
    await db.flush()

    event = CallEvent(
        call_id=call.id,
        event_type="created",
        payload=json.dumps({"direction": call_data.direction.value})
    )
    db.add(event)

    await db.commit()
    await db.refresh(call)
    return call

async def add_call_event(db: AsyncSession, call: Call, event_data: CallEventCreate) -> CallEvent:
    payload_str = json.dumps(event_data.payload) if event_data.payload else None
    event = CallEvent(
        call_id=call.id,
        event_type=event_data.event_type,
        payload=payload_str
    )
    db.add(event)

    if event_data.event_type in EVENT_TO_STATUS:
        call.status = EVENT_TO_STATUS[event_data.event_type]
        if event_data.event_type in ("hung_up", "failed"):
            call.ended_at = datetime.utcnow()

    await db.commit()
    await db.refresh(event)
    return event

async def get_call_by_id(db: AsyncSession, tenant: Tenant, call_id: str) -> Call | None:
    result = await db.execute(
        select(Call)
        .options(selectinload(Call.events))
        .where(Call.id == call_id, Call.tenant_id == tenant.id)
    )
    return result.scalar_one_or_none()

async def list_calls(
    db: AsyncSession,
    tenant: Tenant,
    status: CallStatus | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    limit: int = 20,
    offset: int = 0
) -> tuple[list[Call], int]:
    query = select(Call).where(Call.tenant_id == tenant.id)
    count_query = select(func.count()).select_from(Call).where(Call.tenant_id == tenant.id)

    if status:
        query = query.where(Call.status == status)
        count_query = count_query.where(Call.status == status)

    if start_date:
        query = query.where(Call.started_at >= start_date)
        count_query = count_query.where(Call.started_at >= start_date)

    if end_date:
        query = query.where(Call.started_at <= end_date)
        count_query = count_query.where(Call.started_at <= end_date)

    query = query.order_by(Call.started_at.desc()).offset(offset).limit(limit)

    result = await db.execute(query)
    calls = list(result.scalars().all())

    count_result = await db.execute(count_query)
    total = count_result.scalar()

    return calls, total
