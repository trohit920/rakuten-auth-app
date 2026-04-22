# Auth App -- Minimal Authentication Service

A full-stack authentication application with a FastAPI backend and React (TypeScript) frontend.

## Tech Stack

| Layer     | Choice                       | Rationale                                                    |
|-----------|------------------------------|--------------------------------------------------------------|
| Backend   | Python / FastAPI             | Automatic OpenAPI docs, Pydantic validation, async-ready     |
| Database  | SQLite (SQLAlchemy ORM)      | Zero-config, file-based, sufficient for demo scope           |
| Auth      | JWT (python-jose) + bcrypt   | Stateless tokens, industry-standard password hashing         |
| Frontend  | React 19 + TypeScript + Vite | Type-safe SPA with fast dev server and optimized builds      |
| Routing   | react-router-dom v7          | Declarative routing with protected route support             |

## Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI app entry point, CORS config
│   │   ├── config.py          # Environment-based settings
│   │   ├── database.py        # SQLAlchemy engine and session
│   │   ├── models.py          # User ORM model
│   │   ├── schemas.py         # Pydantic request/response schemas
│   │   ├── security.py        # JWT and bcrypt utilities
│   │   ├── dependencies.py    # Auth dependency (token extraction)
│   │   └── routes/
│   │       ├── auth.py        # POST signup, signin, signout
│   │       └── user.py        # GET /api/me (protected)
│   ├── tests/
│   │   ├── conftest.py        # Test fixtures (in-memory DB)
│   │   ├── test_auth.py       # Auth endpoint tests
│   │   ├── test_user.py       # Profile endpoint tests
│   │   └── test_security.py   # Unit tests for JWT and hashing
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/client.ts      # Typed HTTP client
│   │   ├── types/auth.ts      # Shared TypeScript interfaces
│   │   ├── context/AuthContext.tsx  # React Context for auth state
│   │   ├── components/ProtectedRoute.tsx
│   │   ├── pages/
│   │   │   ├── SignUp.tsx
│   │   │   ├── SignIn.tsx
│   │   │   └── Profile.tsx
│   │   └── App.tsx
│   └── package.json
└── REPORT.md
```

## Prerequisites

- Python 3.11+
- Node.js 18+
- npm 9+

## Getting Started

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Optionally copy and edit environment variables:

```bash
cp .env.example .env
```

Start the server on port 8080:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

The API is now available at `http://localhost:8080`. Interactive docs at `http://localhost:8080/docs`.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

### 3. Run Tests

Backend tests (from the `backend/` directory):

```bash
python -m pytest tests/ -v
```

## API Endpoints

| Method | Path                  | Auth     | Description             |
|--------|-----------------------|----------|-------------------------|
| POST   | `/api/auth/signup`    | Public   | Register a new account  |
| POST   | `/api/auth/signin`    | Public   | Login and receive JWT   |
| GET    | `/api/me`             | Required | Get current user profile|
| POST   | `/api/auth/signout`   | Public   | Sign out (client-side)  |
| GET    | `/api/health`         | Public   | Liveness check          |

### Request / Response Examples

**Sign Up**
```json
POST /api/auth/signup
{"email": "user@example.com", "password": "securepass123"}

201 {"token": "eyJ...", "token_type": "bearer"}
```

**Sign In**
```json
POST /api/auth/signin
{"email": "user@example.com", "password": "securepass123"}

200 {"token": "eyJ...", "token_type": "bearer"}
```

**Get Profile**
```json
GET /api/me
Authorization: Bearer eyJ...

200 {"id": 1, "email": "user@example.com", "created_at": "2026-04-22T..."}
```
