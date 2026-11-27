.PHONY: db-up db-down web api

db-up:
	docker compose up -d db

db-down:
	docker compose down

web:
	bun run dev

api:
	cd apps/server && .venv/bin/uvicorn app.main:app --reload
