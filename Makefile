.PHONY: up down worker scheduler

up:
	docker compose up -d

down:
	docker compose down

worker:
	uv run taskiq worker jplus.broker:broker

scheduler:
	uv run taskiq scheduler jplus.broker:scheduler
