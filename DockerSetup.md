
# KARYOMI Docker Setup

## Requirements
- Docker Desktop
- Docker Compose

## Installation

1. Clone the repository.
2. Open the project root in the terminal.
3. Copy .env.example to .env.
4. Optionally configure OPENAI_API_KEY.

## Build and start

docker compose up --build

## Open KARYOMI

Frontend:
http://localhost:8080

Node voice gateway:
http://localhost:3001/health

Python AI service:
http://localhost:8001/health

Python API documentation:
http://localhost:8001/docs

## Stop containers

docker compose down

## Rebuild

docker compose down
docker compose up --build

## View logs

docker compose logs -f

## Restart one service

docker compose restart ai-python
docker compose restart voice-node
docker compose restart frontend
