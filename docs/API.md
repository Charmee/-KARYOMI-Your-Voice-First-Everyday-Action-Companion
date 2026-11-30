# KARYOMI API notes

## Python AI service (port 8001)
- `GET /health` — service health.
- `POST /v1/intent` — deterministic multilingual task intent extraction.
- `POST /v1/chat` — AI Coach. Uses OpenAI Chat Completions if `OPENAI_API_KEY` is configured; otherwise returns local fallback guidance.

Example chat body:
```json
{"message":"Help me plan my day","language":"English","profile":{"name":"Alex","goals":"Improve focus"},"tasks":[{"title":"Prepare demo","priority":"high"}]}
```

## Node gateway (port 3001)
- `GET /health` — gateway health.
- `POST /api/voice/command` — forwards voice/text commands to Python intent service and optionally Laravel task API.
- `POST /api/assistant/chat` — forwards assistant questions and relevant context to Python.

## Frontend storage
Tasks, profile, preferences, conversation and activity are stored locally in browser `localStorage` under `karyomi.v2`. This MVP does not expose an authenticated cloud sync endpoint.
