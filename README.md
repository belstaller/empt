# boilerplate project test

A production-ready full-stack application built with **Next.js** (frontend) and **Python / FastAPI** (backend), structured using **Clean Architecture** principles.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Tech Stack](#tech-stack)
3. [Getting Started](#getting-started)
4. [Project Structure](#project-structure)
5. [Clean Architecture Layers](#clean-architecture-layers)
6. [API Reference](#api-reference)
7. [Environment Variables](#environment-variables)
8. [Linting & Formatting](#linting--formatting)
9. [Testing](#testing)

---

## Project Overview

This boilerplate provides a solid starting point for building scalable, maintainable full-stack applications. The backend follows Clean Architecture, ensuring that business logic is completely decoupled from frameworks, databases, and delivery mechanisms.

---

## Tech Stack

| Layer      | Technology                  |
|------------|-----------------------------|
| Frontend   | Next.js 14 (App Router)     |
| Backend    | Python 3.11+, FastAPI       |
| Validation | Pydantic v2                 |
| Linting    | ESLint, Ruff, Mypy          |
| Formatting | Prettier, Black             |

---

## Getting Started

### Prerequisites

- Node.js >= 18.x
- Python >= 3.11
- pip or [uv](https://github.com/astral-sh/uv)

### Backend Setup

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
# .venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Start the FastAPI development server
uvicorn src.interfaces.api.main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Copy environment variables
cp .env.local.example .env.local

# Start the Next.js development server
npm run dev
```

The frontend will be available at `http://localhost:3000` and the backend API at `http://localhost:8000`.

---

## Project Structure

```
.
├── frontend/                        # Next.js application
│   ├── app/                         # App Router pages & layouts
│   ├── components/                  # Shared React components
│   ├── lib/                         # API client & utilities
│   ├── public/                      # Static assets
│   ├── package.json
│   └── tsconfig.json
│
├── src/                             # Python backend (Clean Architecture)
│   ├── domain/                      # Entities, Value Objects, Interfaces
│   ├── application/                 # Use Cases, DTOs, Application Services
│   ├── infrastructure/              # DB clients, repo implementations
│   └── interfaces/                  # FastAPI routes, controllers
│
├── tests/                           # Backend test suite
├── requirements.txt                 # Python dependencies
├── pyproject.toml                   # Python tooling config
├── .env.example                     # Environment variable template
└── README.md
```

---

## Clean Architecture Layers

This project strictly enforces Clean Architecture dependency rules:

```
interfaces → application → domain
infrastructure → application → domain
```

### `src/domain/` — The Core

The heart of the application. Contains pure business logic with **zero external dependencies**.

- **Entities** — Objects with identity and lifecycle (e.g., `Item`)
- **Value Objects** — Immutable, equality-by-value objects (e.g., `ItemName`)
- **Repository Interfaces** — Abstract contracts for data access (e.g., `ItemRepository`)
- **Domain Services** — Logic that spans multiple entities
- **Domain Exceptions** — Business rule violations

> ✅ Imports: nothing outside `domain/`
> ❌ Forbidden: ORMs, HTTP types, `process.env`, logging frameworks

---

### `src/application/` — Orchestration

Coordinates domain objects to fulfil use cases. Knows **what** to do, not **how**.

- **Use Cases** — Single-responsibility classes with an `execute(dto)` method
- **DTOs** — Input/output data contracts (Pydantic models)
- **Mappers** — Domain entity ↔ DTO transformations

> ✅ Imports: `domain/`, `application/`
> ❌ Forbidden: `infrastructure/`, `interfaces/`, ORM calls, HTTP clients

---

### `src/infrastructure/` — Implementation Details

All I/O lives here. Implements interfaces defined in `domain/`.

- **Repository Implementations** — Concrete data access (in-memory, SQLite, Postgres, etc.)
- **External HTTP Clients** — Third-party API adapters
- **ORM Models / DB Clients** — Database wiring

> ✅ Imports: `domain/`, `application/`, third-party libraries
> ❌ Forbidden: `interfaces/`, business logic, hardcoded credentials

---

### `src/interfaces/` — Delivery Mechanism

Entry points into the application. Translates HTTP requests into use case calls.

- **FastAPI Routers** — Route handlers (thin controllers)
- **Request/Response Models** — HTTP-layer schemas
- **Dependency Injection** — Wires infrastructure into use cases

> ✅ Imports: `application/` (use cases, DTOs), FastAPI types
> ❌ Forbidden: domain entities, direct DB calls, business logic

---

## API Reference

| Method | Endpoint           | Description        |
|--------|--------------------|--------------------|
| GET    | `/health`          | Health check       |
| GET    | `/api/v1/items`    | List all items     |
| GET    | `/api/v1/items/{id}` | Get item by ID  |
| POST   | `/api/v1/items`    | Create a new item  |

Interactive docs available at `http://localhost:8000/docs` (Swagger UI) and `http://localhost:8000/redoc`.

---

## Environment Variables

### Backend (`.env`)

```env
APP_ENV=development
APP_HOST=0.0.0.0
APP_PORT=8000
LOG_LEVEL=info
DATABASE_URL=sqlite:///./app.db
ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (`.env.local`)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Linting & Formatting

### Backend

```bash
# Format
black src/ tests/

# Lint
ruff check src/ tests/

# Type check
mypy src/
```

### Frontend

```bash
cd frontend

# Lint
npm run lint

# Format
npm run format
```

---

## Testing

### Backend

```bash
pytest tests/ -v --cov=src
```

### Frontend

```bash
cd frontend
npm run test
```
