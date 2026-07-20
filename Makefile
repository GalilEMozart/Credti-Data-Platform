.PHONY: link test

link:
	uv run ruff check .

run:
	uv run main.py

test:
	uv run pytest
