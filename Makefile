.PHONY: build run stop freeze clean

run-build:
	docker-compose up --build

run:
	docker-compose up -d

stop:
	docker-compose down

freeze:
	pip freeze > requirements.txt

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
