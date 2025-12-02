# Plan: FreeSWITCH Call Gateway API

## Task Description
Build a backend-focused service that exposes a clean HTTP API for managing and observing voice calls handled by a FreeSWITCH cluster. The service provides call control endpoints (create, events, list, details) with tenant-aware isolation for multi-customer environments. This does NOT run FreeSWITCH itself but provides the API layer for integration.

**Stack:**
- Frontend: Vite + Vue 3 + TypeScript + Pinia (admin dashboard for viewing calls)
- Backend: FastAPI + uvicorn + Python (uv)
- Database: SQLite

## Objective
Deliver a running full-stack application with:
1. A FastAPI backend exposing tenant-scoped call management APIs
2. SQLite database with Tenants, Calls, and CallEvents tables
3. A Vue 3 admin dashboard for viewing calls and events
4. Comprehensive API documentation via OpenAPI/Swagger
5. Tests demonstrating tenant isolation and API functionality

## Problem Statement
Organizations managing voice calls through FreeSWITCH need a clean HTTP API layer to:
- Track call lifecycle (created, answered, bridged, hung_up)
- Isolate data between multiple tenants/customers
- Query historical and active calls with filtering/pagination
- Integrate with external systems via REST APIs

## Solution Approach
Build a layered architecture:
1. **API Layer**: FastAPI routes with dependency injection for tenant validation
2. **Service Layer**: Business logic for call state management
3. **Data Layer**: SQLAlchemy 2.x models with SQLite backend
4. **Frontend**: Vue 3 dashboard consuming the API

**Request Flow:**
1. Client sends request with `X-Tenant-Key` header
2. `get_current_tenant` dependency validates key, loads Tenant model
3. Route handler processes request within tenant scope
4. Response returns JSON with call data

## Relevant Files

### New Files

**Backend:**
- `server/app/main.py` - FastAPI app factory, router includes
- `server/app/api/routes/calls.py` - Call management endpoints
- `server/app/api/routes/health.py` - Health check endpoint
- `server/app/core/config.py` - Configuration settings
- `server/app/dependencies/tenants.py` - Tenant auth dependency
- `server/app/models/tenant.py` - Tenant SQLAlchemy model
- `server/app/models/call.py` - Call SQLAlchemy model
- `server/app/models/call_event.py` - CallEvent SQLAlchemy model
- `server/app/models/__init__.py` - Model exports
- `server/app/db/session.py` - Database session management
- `server/app/db/base.py` - SQLAlchemy base class
- `server/app/schemas/call.py` - Pydantic schemas for calls
- `server/app/schemas/tenant.py` - Pydantic schemas for tenants
- `server/app/services/call_service.py` - Call business logic
- `server/tests/test_calls_api.py` - API tests
- `server/tests/test_tenant_isolation.py` - Tenant scoping tests
- `server/tests/conftest.py` - Test fixtures
- `server/pyproject.toml` - Python project config
- `server/README.md` - Backend documentation

**Frontend:**
- `client/index.html` - HTML entry point
- `client/src/main.ts` - Vue app entry
- `client/src/App.vue` - Root component
- `client/src/views/CallsView.vue` - Calls list view
- `client/src/views/CallDetailView.vue` - Single call detail
- `client/src/components/CallTable.vue` - Calls table component
- `client/src/components/CallEventList.vue` - Events list component
- `client/src/components/TenantHeader.vue` - Tenant key input
- `client/src/stores/calls.ts` - Pinia calls store
- `client/src/stores/tenant.ts` - Pinia tenant store
- `client/src/api/client.ts` - API client with tenant header
- `client/src/api/calls.ts` - Calls API functions
- `client/src/router/index.ts` - Vue Router config
- `client/src/types/index.ts` - TypeScript types
- `client/vite.config.ts` - Vite configuration
- `client/package.json` - Node dependencies
- `client/tsconfig.json` - TypeScript config

**Database:**
- `server/app/db/init_db.py` - Database initialization with seed data

### Dependencies

**Frontend:**
```bash
npm create vite@latest client -- --template vue-ts
cd client
npm install
npm install pinia vue-router@4 axios
npm install -D @types/node
```

**Backend:**
```bash
cd server
uv init --app
uv add fastapi "uvicorn[standard]" sqlalchemy aiosqlite pydantic-settings
uv add --dev pytest pytest-asyncio httpx
```

## Implementation Phases

### Phase 1: Foundation
- Scaffold frontend (Vite + Vue 3 + TypeScript + Pinia) and backend (FastAPI + uv)
- Initialize SQLite database with tables
- Configure environment variables and CORS
- Run both services to confirm they boot

### Phase 2: Core Implementation
- Implement Tenant, Call, CallEvent models
- Build tenant authentication dependency
- Create call management API endpoints
- Implement Vue components for call viewing

### Phase 3: Integration & Polish
- Wire frontend to live backend
- Add filtering and pagination
- Implement call status transitions on events
- Add error handling and validation

## Step by Step Tasks

### 1. Bootstrap & Verify Stack
- Create `/home/user/app/server` directory for backend
- Create `/home/user/app/client` directory for frontend
- Initialize backend with `uv init --app` and add dependencies
- Initialize frontend with `npm create vite@latest . -- --template vue-ts`
- Start backend on port 8000, frontend on port 5173 to confirm boot

### 2. Backend & Database Foundation
- Create SQLAlchemy base class in `db/base.py`
- Create database session management in `db/session.py`
- Define Tenant model with: id (UUID), name, api_key (unique), created_at
- Define Call model with: id (UUID), tenant_id (FK), direction (enum), from_number, to_number, status (enum), started_at, ended_at
- Define CallEvent model with: id (UUID), call_id (FK), event_type, payload (JSON), created_at
- Create database initialization script with seed tenants

### 3. Backend API Implementation
- Create Pydantic schemas for requests/responses
- Implement `get_current_tenant` dependency that:
  - Reads `X-Tenant-Key` header
  - Validates against database
  - Returns Tenant or raises 401/403
- Implement endpoints:
  - `POST /calls` - Create new call
  - `POST /calls/{call_id}/events` - Add event, update call status
  - `GET /calls` - List calls with filters (status, date range) and pagination
  - `GET /calls/{call_id}` - Get call with events
  - `GET /health` - Health check

### 4. Frontend Foundation
- Configure Vite with API proxy to backend
- Set up Vue Router with routes: `/` (calls list), `/calls/:id` (detail)
- Create Pinia stores for tenant state and calls data
- Create API client with `X-Tenant-Key` header injection
- Create TenantHeader component for API key input

### 5. Frontend Feature Implementation
- Create CallTable component with:
  - Sortable columns (id, direction, from, to, status, started_at)
  - Status badges with colors
  - Click to view detail
- Create CallsView with:
  - Filter controls (status dropdown, date range)
  - Pagination controls
  - CallTable display
- Create CallDetailView with:
  - Call metadata display
  - CallEventList showing all events in timeline
- Create CallEventList component with event timeline

### 6. Testing & Verification
- Backend unit tests for call service
- Backend integration tests for API routes
- Test tenant isolation (tenant A cannot see tenant B's calls)
- Frontend: verify components render correctly
- Full-system: start both servers, create calls via API, view in dashboard

### 7. Browser UI Testing

### User Story Workflow 1: Set Tenant Key and View Calls
Validates that a user can enter their tenant API key and see their calls.

- [] Open public URL at `https://5173-<sandbox_id>.e2b.app`
- [] Locate the tenant API key input field in the header
- [] Enter the demo tenant API key: `demo-tenant-key-123`
- [] Click "Connect" or press Enter
- [] CONFIRM: Calls list populates with tenant's calls, showing call IDs, direction, status, phone numbers

### User Story Workflow 2: Filter Calls by Status
Validates that filtering calls by status works correctly.

- [] Open public URL and connect with tenant key
- [] Locate the status filter dropdown
- [] Select "active" from the status filter
- [] CONFIRM: Only calls with "active" status are displayed
- [] Change filter to "completed"
- [] CONFIRM: Only completed calls are shown

### User Story Workflow 3: View Call Details and Events
Validates that clicking a call shows its full details and event timeline.

- [] Open public URL and connect with tenant key
- [] Click on a call row in the table
- [] CONFIRM: Navigated to call detail page showing full call information
- [] CONFIRM: Event timeline displays chronological events (created, answered, etc.)
- [] Click back button to return to calls list
- [] CONFIRM: Returns to filtered calls list

### User Story Workflow 4: Pagination Through Calls
Validates that pagination controls work for large call lists.

- [] Open public URL and connect with tenant key
- [] CONFIRM: Calls list shows first page of results
- [] Locate pagination controls at bottom of table
- [] Click "Next" or page 2 button
- [] CONFIRM: New set of calls displayed
- [] Click "Previous" or page 1 button
- [] CONFIRM: Original first page of calls displayed

## Testing Strategy
- **Backend**: Unit tests for services, integration tests for API routes with test database, tenant isolation tests
- **Database**: Schema validation, seed data verification, relationship integrity checks
- **Frontend**: Component rendering tests, API client mocking, store state management tests

## Acceptance Criteria
1. Backend starts successfully on port 8000
2. Frontend starts successfully on port 5173
3. `POST /calls` creates a new call and returns it with UUID
4. `POST /calls/{id}/events` appends event and updates call status
5. `GET /calls` returns paginated, filterable call list
6. `GET /calls/{id}` returns call with all events
7. Tenant A cannot access Tenant B's calls (returns 404)
8. Frontend displays calls list with working filters
9. Frontend shows call detail with event timeline
10. All tests pass

## Validation Commands

**Backend:**
```bash
# Start server
cd /home/user/app/server
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Run tests
uv run pytest -v

# Test API manually
curl -X POST http://localhost:8000/calls \
  -H "Content-Type: application/json" \
  -H "X-Tenant-Key: demo-tenant-key-123" \
  -d '{"from_number": "+1234567890", "to_number": "+0987654321", "direction": "outbound"}'
```

**Frontend:**
```bash
# Start dev server
cd /home/user/app/client
npm run dev -- --host 0.0.0.0 --port 5173

# Build production
npm run build
```

**Full-Stack:**
```bash
# Start backend in background
cd /home/user/app/server && uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 &

# Start frontend
cd /home/user/app/client && npm run dev -- --host 0.0.0.0 --port 5173

# Test health
curl http://localhost:8000/health

# Access dashboard at http://localhost:5173
```

## Notes
- The service does NOT connect to a real FreeSWITCH instance
- Focus is on clean API design and tenant isolation
- Status enum values: pending, initiating, ringing, active, completed, failed
- Event types: created, answered, bridged, held, unheld, transferred, hung_up
- Default pagination: limit=20, offset=0
- API key validation is simple string match (production would use hashing)
- CORS configured for frontend origin
