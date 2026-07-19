.PHONY: link test

link:
	ruff check .

run:
	uv run main.py

test:
	pytest
