# topic: Birds

A bird grid with a details pop-up. Data comes from a FastAPI backend with SQLAlchemy storage. The React (Vite) frontend calls the backend through the `/api` dev proxy.

## Configuration

Copy `.env.example` to `.env` in the repository root and adjust it:

| Variable | Used by | Description |
| --- | --- | --- |
| `DATABASE_URL` | backend | SQLAlchemy database URL. Defaults to a local SQLite file `sqlite:///./birds.db`. |
| `BACKEND_URL` | frontend (Vite dev server) | Target of the `/api` proxy. Defaults to `http://localhost:8000`. |

Both apps read the root `.env`. Real environment variables take precedence.

## Run the backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

On startup the backend creates its tables and seeds sample birds. Seeding is idempotent, so it never adds duplicates.

Endpoints:

- `GET /api/birds`: list of birds for the grid (`id`, `name`, `thumbnail_url`)
- `GET /api/birds/{bird_id}`: one bird's details (`id`, `name`, `habitat`, `diet`, `fun_fact`, `photo_url`). Returns 404 for an unknown ID.

## Run the frontend

```bash
cd frontend
npm install
npm run dev
```

Open the URL Vite prints, usually http://localhost:5173.

## Tests

```bash
cd backend && pytest
cd frontend && npm test
```
"# pr-test" 
