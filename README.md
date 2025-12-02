# FreeSWITCH Call Gateway

A multi-tenant API service for managing and observing voice calls, designed to integrate with FreeSWITCH clusters.

## Overview

This application provides:
- REST API for call control (create, events, list, details)
- Multi-tenant isolation via API key authentication
- Vue 3 admin dashboard for call monitoring
- SQLite database for call and event storage

## Requirements

- Python 3.11+
- Node.js 20+
- uv (Python package manager)

## Quick Start

### Backend

```bash
cd server

# Install dependencies (if not already done)
uv sync

# Start the server
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at http://localhost:8000

### Frontend

```bash
cd client

# Install dependencies (if not already done)
npm install

# Start dev server
npm run dev -- --host 0.0.0.0 --port 5173
```

The dashboard will be available at http://localhost:5173

## API Authentication

All API requests require the `X-Tenant-Key` header with a valid tenant API key.

Demo tenant key: `demo-tenant-key-123`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /calls | Create a new call |
| GET | /calls | List calls (with filters) |
| GET | /calls/{id} | Get call details with events |
| POST | /calls/{id}/events | Add event to a call |

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic, uvicorn
- **Frontend**: Vue 3, TypeScript, Pinia, Vue Router, Axios
- **Database**: SQLite (async via aiosqlite)
