from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import health, calls
from app.db.session import init_db
from app.db.init_db import seed_data

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    try:
        await seed_data()
    except Exception:
        pass  # Seed data already exists
    yield

app = FastAPI(
    title="FreeSWITCH Call Gateway",
    description="API for managing and observing voice calls",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(calls.router)
