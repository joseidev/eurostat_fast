.PHONY: clean build run stop

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

run-build:
	docker-compose up -build

run:
	docker-compose up -d

stop:
	docker-compose down