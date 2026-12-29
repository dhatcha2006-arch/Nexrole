.PHONY: install run test

install:
	pip install -r requirements.txt

run:
	python3 wsgi.py

test:
	pytest -q
