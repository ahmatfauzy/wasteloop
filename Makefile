.PHONY: db-up db-down db-upgrade web api

db-up:
	docker compose up -d db

db-down:
	docker compose down

db-upgrade:
	cd apps/server && .venv/bin/alembic upgrade head

web:
	bun run dev

api:
	cd apps/server && .venv/bin/python -m app.run
