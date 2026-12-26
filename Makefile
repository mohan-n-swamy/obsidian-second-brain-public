.PHONY: start

VENV := .venv

start: .env $(VENV)/bin/python
	$(VENV)/bin/python bin/vault-linter.py vaults/knowledge-garden --strict
	$(VENV)/bin/python -m unittest discover -s tests -v

.env:
	cp .env.example .env

$(VENV)/bin/python:
	python3 -m venv $(VENV)
