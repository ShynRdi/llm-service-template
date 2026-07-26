.PHONY: install run test lint format typecheck check docker-up docker-down

install:
	uv sync

run:
	uv run python -m app

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run mypy app

check: lint typecheck test

docker-up:
	docker compose up --build

docker-down:
	docker compose down
