# Wasteloop AI

Monorepo starter with a React + TypeScript frontend, FastAPI backend, PostgreSQL database, and Cloudinary file storage.

## Structure

```text
apps/
  server/       FastAPI application
  web/          React application (Vite)
packages/
  db/           Prisma schema, migrations, and client
  shared/       TypeScript API response types
  ui/           Tailwind theme and shared shadcn/ui components
compose.yaml    Local PostgreSQL service
```

## Requirements

- Bun 1.4.4 or newer
- Python 3.11 or newer
- Docker with the Compose plugin, for the local PostgreSQL service

## Run locally

1. Copy `.env.example` to `.env` and set your Cloudinary credentials.
2. Start PostgreSQL with `make db-up`.
3. Install monorepo dependencies with `bun install`.
4. Generate Prisma Client with `bun run db:generate`.
5. Apply the local PostgreSQL schema with `bun run db:migrate`.
6. Install the API dependencies with `cd apps/server && python3 -m venv .venv && .venv/bin/pip install -e .`.
7. In one terminal, run `make api`; in another, run `make web`.
8. Open the Vite URL shown in the terminal, normally `http://localhost:5173`.

The API docs are available at `http://localhost:8000/docs`. `GET /api/health` checks PostgreSQL connectivity. `POST /api/uploads` accepts a multipart form field named `file` and sends it to the configured Cloudinary folder.

## Packages

- `packages/db` owns the Prisma schema, migrations, and generated TypeScript client. Prisma Client is for Node.js/TypeScript; the FastAPI service stays in Python and currently uses PostgreSQL only for its health check.
- `packages/ui` holds shared shadcn/ui components, Tailwind CSS v4 theme tokens, and the `cn` class helper. Add components from `apps/web` with `bunx shadcn@latest add <component>`.
- `packages/shared` holds TypeScript API response types.

Run `bun run db:migrate` for local development. For deployment, run `bun run db:deploy` against the target database after setting `DATABASE_URL`.

## Environment

`DATABASE_URL` uses the SQLAlchemy `postgresql+psycopg` driver; the Prisma config normalizes it to a standard PostgreSQL URL. `WEB_ORIGINS` accepts a comma-separated list of browser origins. Cloudinary credentials stay in `.env`, which is ignored by Git.

The React screen is a technical starter page, drafted without product visual direction. Its initial design dials are ENERGY 1 / RHYTHM 1 / MOTION 1. It provides API loading, error, and connected states plus a keyboard-accessible refresh control.
