# Cosmetic CRM

Cosmetic formulation CRM with a React/Vite frontend, Nginx gateway, FastAPI services and PostgreSQL databases.

## Architecture

- `frontend` — React 18 + React Router + Vite; production assets served by Nginx.
- `gateway` — routes `/api/projects`, `/api/ingredients` and `/api/calc` to backend services.
- `services/projects` — projects and products API.
- `services/ingredients` — ingredient catalogue API.
- `services/calc` — formula material-cost calculation API.
- `projects_db`, `ingredients_db` — separate PostgreSQL databases.

## Run locally

Requirements: Docker Engine and Docker Compose v2.

```bash
docker compose up --build -d
docker compose ps
```

Open the application at <http://localhost:3000>.

Useful endpoints:

- Frontend: `http://localhost:3000/`
- Projects API through gateway: `http://localhost:3000/api/projects`
- Ingredients API through gateway: `http://localhost:3000/api/ingredients`
- Calculator API through gateway: `http://localhost:3000/api/calc/calculate`
- Gateway health: `http://localhost/health`

Stop services:

```bash
docker compose down
```

Stop and remove local database volumes (DESTRUCTIVE):

```bash
docker compose down -v
```

The Compose configuration opts into SQLAlchemy `create_all` for the two CRUD services on startup. This is a lightweight bootstrap for this project, not a substitute for versioned Alembic migrations in a production deployment.

## Frontend development

```bash
cd frontend
npm ci
npm test
npm run build
npm run dev
```

The Vite dev server proxies `/api` to `http://localhost:80`; start the Compose gateway before using API-backed pages in dev mode.

## Backend tests

```bash
cd services/projects
python -m pip install -r requirements.txt
pytest
```

The projects API tests use an isolated in-memory SQLite database and override the application's DB dependency. They do not require a running PostgreSQL server.

## CI

GitHub Actions runs on pushes to `main`/`master`, pull requests and manual dispatch:

1. Frontend dependency installation (`npm ci`), Node smoke tests and Vite production build.
2. Projects service pytest suite.
3. Docker image builds for `projects`, `ingredients` and `calc` (no image is pushed).

## Routing and 404 behaviour

The frontend Nginx configuration serves `/index.html` for client-side routes, including direct navigation and browser refresh on `/projects/:id`, `/ingredients` and `/calc`. React Router renders an in-app not-found page for unknown frontend paths. API requests remain under `/api/` and are proxied to the gateway; backend resource lookups can still correctly return HTTP 404 when an entity does not exist.

## Configuration and secrets

Do not commit `.env` or production credentials. `.env.example` is a template only. The Compose file currently contains development database credentials; replace them with secret-managed values before deploying outside a local development environment.
