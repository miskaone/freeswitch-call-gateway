import asyncio
from app.db.session import engine, async_session, init_db
from app.models import Tenant, Call, CallEvent, CallDirection, CallStatus
from app.db.base import Base
import json
from datetime import datetime, timedelta

async def seed_data():
    async with async_session() as db:
        # Create demo tenants
        tenant1 = Tenant(
            id="tenant-1-uuid",
            name="Demo Company",
            api_key="demo-tenant-key-123"
        )
        tenant2 = Tenant(
            id="tenant-2-uuid",
            name="Test Corp",
            api_key="test-tenant-key-456"
        )
        db.add_all([tenant1, tenant2])
        await db.flush()

        # Create sample calls for tenant1
        now = datetime.utcnow()
        calls_data = [
            {"direction": CallDirection.OUTBOUND, "from": "+15551234567", "to": "+15559876543", "status": CallStatus.COMPLETED, "hours_ago": 2},
            {"direction": CallDirection.INBOUND, "from": "+15552223333", "to": "+15551234567", "status": CallStatus.ACTIVE, "hours_ago": 0},
            {"direction": CallDirection.OUTBOUND, "from": "+15551234567", "to": "+15554445555", "status": CallStatus.RINGING, "hours_ago": 0},
            {"direction": CallDirection.INBOUND, "from": "+15556667777", "to": "+15551234567", "status": CallStatus.COMPLETED, "hours_ago": 5},
            {"direction": CallDirection.OUTBOUND, "from": "+15551234567", "to": "+15558889999", "status": CallStatus.FAILED, "hours_ago": 1},
        ]

        for i, data in enumerate(calls_data):
            started = now - timedelta(hours=data["hours_ago"])
            ended = started + timedelta(minutes=5) if data["status"] in [CallStatus.COMPLETED, CallStatus.FAILED] else None

            call = Call(
                id=f"call-{i+1}-uuid",
                tenant_id=tenant1.id,
                direction=data["direction"],
                from_number=data["from"],
                to_number=data["to"],
                status=data["status"],
                started_at=started,
                ended_at=ended
            )
            db.add(call)
            await db.flush()

            # Add events based on status
            events = [("created", started)]
            if data["status"] in [CallStatus.RINGING, CallStatus.ACTIVE, CallStatus.COMPLETED]:
                events.append(("ringing", started + timedelta(seconds=5)))
            if data["status"] in [CallStatus.ACTIVE, CallStatus.COMPLETED]:
                events.append(("answered", started + timedelta(seconds=15)))
            if data["status"] == CallStatus.COMPLETED:
                events.append(("hung_up", ended))
            if data["status"] == CallStatus.FAILED:
                events.append(("failed", ended))

            for event_type, created_at in events:
                event = CallEvent(
                    call_id=call.id,
                    event_type=event_type,
                    payload=json.dumps({"auto_generated": True}),
                    created_at=created_at
                )
                db.add(event)

        await db.commit()
        print("Seed data created successfully!")

async def main():
    await init_db()
    await seed_data()

if __name__ == "__main__":
    asyncio.run(main())
