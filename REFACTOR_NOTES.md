# Refactoring notes

## What was corrected

### 1. Frontend routing and refreshes
- Nginx now tries the requested file, then a directory index, then the SPA `index.html`.
- React Router has an explicit wildcard route, so unknown frontend URLs render a helpful in-app page instead of a blank screen.
- Added Node built-in smoke tests for the registered application routes and the Nginx SPA fallback.

### 2. Database startup and test isolation
- Removed database schema creation from module import time in the projects API. Importing the ASGI app during test collection must not try to connect to a real PostgreSQL server.
- Both CRUD services support explicit `AUTO_CREATE_TABLES=true` startup bootstrapping. Compose enables this for local development.
- Projects API tests now use a shared in-memory SQLite database (`StaticPool`) and create/drop their own schema. Added not-found and nested product relationship coverage.
- Replaced a mutable Pydantic list default with `Field(default_factory=list)`.

### 3. Calculator input validation
- Ingredient IDs must be positive.
- Percentages must be between 0 and 100.

### 4. Reproducible CI/build
- Restored a GitHub Actions workflow for frontend tests/build, backend API tests and Docker image build checks.
- Frontend Docker build uses `npm ci` instead of `npm install`, honoring the committed lockfile.
- Added run/test/deploy notes to README.

## Verification performed in this environment

- `node --test`: PASS (2 frontend smoke tests).
- `python -m compileall -q services`: PASS (Python syntax compilation).
- `npm run build`: NOT VERIFIED — the local environment did not have Vite installed; `npm ci` could not complete because package registry DNS/network access was unavailable.
- `pytest`: NOT VERIFIED — Python package installation could not reach the package index.
- Docker Compose/image build: NOT VERIFIED — Docker CLI is not installed in this environment.

The GitHub Actions workflow is configured to perform the missing dependency-backed checks on GitHub runners. A green CI run is still required before treating the deployment as verified.

## Security note

The uploaded archive contained a root `.env` file. It was deliberately excluded from the refactored archive and was not copied into the deliverable. If it contained real credentials or tokens, rotate them. The file was not part of the tracked Git files shown by the archive's Git index.
