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

Jalankan perintah berikut dari root repository. Jika file `.env` belum ada, buat dari template:

```sh
cp .env.example .env
```

Isi kredensial Cloudinary di `.env` jika ingin mencoba upload. Nilai host, port, database, dan URL API juga diatur di file itu.

Pasang dependensi dan siapkan PostgreSQL:

```sh
bun install
uv sync --project apps/server
make db-up
make db-upgrade
```

Jalankan API dan frontend bersamaan dengan Turborepo dari root repository:

```sh
bun run dev
```

Turborepo membuka TUI interaktif untuk melihat log dan status kedua proses. Tekan `Ctrl+C` untuk menghentikan keduanya.

Buka `http://localhost:5173` untuk frontend dan `http://127.0.0.1:8000/docs` untuk dokumentasi API. Jika port di `.env` diubah, gunakan port yang baru. `GET /api/health` memeriksa koneksi PostgreSQL. `POST /api/uploads` menerima multipart field bernama `file`, mengunggahnya ke Cloudinary, lalu menyimpan metadatanya di PostgreSQL.

Untuk menjalankan satu proses secara terpisah, gunakan `make api` atau `make web`. Untuk menghentikan PostgreSQL, jalankan `make db-down`.

### Web saja

Pastikan `.env` sudah ada, lalu dari root repository jalankan:

```sh
bun install
make web
```

Buka alamat `http://localhost:<WEB_PORT>`. Web tetap bisa dibuka tanpa FastAPI, tetapi indikator API akan menunjukkan bahwa backend belum terhubung. Agar request API berhasil, `VITE_API_BASE_URL` di `.env` harus mengarah ke backend yang sedang berjalan.

### Backend saja

Pastikan `.env` sudah ada, lalu dari root repository jalankan:

```sh
uv sync --project apps/server
make db-up
make db-upgrade
make api
```

API berjalan di `http://<API_HOST>:<API_PORT>` dan dokumentasi tersedia di `/docs`. PostgreSQL diperlukan untuk health check dan penyimpanan metadata upload. Isi kredensial Cloudinary di `.env` jika ingin mencoba endpoint upload. Hentikan API dengan `Ctrl+C`; PostgreSQL bisa dibiarkan hidup atau dihentikan dengan `make db-down`.

## Packages

- `packages/db` owns the shared SQLAlchemy base, engine factory, and `UploadedAsset` model. Alembic migrations live in `apps/server/migrations`.
- `packages/ui` holds shared shadcn/ui components, Tailwind CSS v4 theme tokens, and the `cn` class helper. Add components from `apps/web` with `bunx shadcn@latest add <component>`.
- `packages/shared` holds TypeScript API response types.

Run `make db-upgrade` to apply local migrations. The upload route removes the Cloudinary file if saving its metadata fails.

## Environment

`DATABASE_URL`, `WEB_ORIGINS`, and `VITE_API_BASE_URL` derive from the related database and port entries in `.env`. `WEB_HOST` and `WEB_PORT` configure Vite; `API_HOST` and `API_PORT` configure Uvicorn. PostgreSQL image, port, and credentials are also read from `.env`. `.env.example` is only a template; `.env` is ignored by Git.

The React screen is a technical starter page, drafted without product visual direction. Its initial design dials are ENERGY 1 / RHYTHM 1 / MOTION 1. It provides API loading, error, and connected states plus a keyboard-accessible refresh control.
