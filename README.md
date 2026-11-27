# Wasteloop AI

Monorepo starter with a React + TypeScript frontend, FastAPI backend, PostgreSQL database, and Cloudinary file storage.

## Structure

```text
apps/
  server/       FastAPI application and Alembic migrations
  web/          React application (Vite)
packages/
  db/           Shared SQLAlchemy models and engine
  shared/       TypeScript API response types
  ui/           Tailwind theme and shared shadcn/ui components
compose.yaml    Local PostgreSQL service
```

## Requirements

- Bun 1.4.4 or newer
- Python 3.11 or newer
- uv for Python dependencies
- Docker with the Compose plugin, for the local PostgreSQL service

## Run locally

1. Copy `.env.example` to `.env`; set hosts, ports, database credentials, and Cloudinary credentials there. Runtime configuration has no code defaults.
2. Start PostgreSQL with `make db-up`.
3. Install monorepo dependencies with `bun install`.
4. Install the API and local database package with `uv sync --project apps/server`.
5. Apply the PostgreSQL schema with `make db-upgrade`.
6. In one terminal, run `make api`; in another, run `make web`.
7. Open the Vite URL shown in the terminal, normally `http://localhost:5173`.

The API docs are available at `http://localhost:8000/docs`. `GET /api/health` checks PostgreSQL connectivity. `POST /api/uploads` accepts a multipart form field named `file`, sends it to Cloudinary, then stores its metadata in PostgreSQL.

## Packages

- `packages/db` owns the shared SQLAlchemy base, engine factory, and `UploadedAsset` model. Alembic migrations live in `apps/server/migrations`.
- `packages/ui` holds shared shadcn/ui components, Tailwind CSS v4 theme tokens, and the `cn` class helper. Add components from `apps/web` with `bunx shadcn@latest add <component>`.
- `packages/shared` holds TypeScript API response types.

Run `make db-upgrade` to apply local migrations. The upload route removes the Cloudinary file if saving its metadata fails.

## Environment

`DATABASE_URL`, `WEB_ORIGINS`, and `VITE_API_BASE_URL` derive from the related database and port entries in `.env`. `WEB_HOST` and `WEB_PORT` configure Vite; `API_HOST` and `API_PORT` configure Uvicorn. PostgreSQL image, port, and credentials are also read from `.env`. `.env.example` is only a template; `.env` is ignored by Git.

The React screen is a technical starter page, drafted without product visual direction. Its initial design dials are ENERGY 1 / RHYTHM 1 / MOTION 1. It provides API loading, error, and connected states plus a keyboard-accessible refresh control.
