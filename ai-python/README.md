# KARYOMI Python AI service

FastAPI intent extraction endpoint. It currently uses transparent deterministic rules for a no-key local MVP. Extend with a consent-aware LLM provider and multilingual STT/TTS after validating product flows.

`POST /v1/intent` body: `{"text":"Remind me to pay electricity bill tomorrow at 10 AM","language":"English","timezone":"Asia/Kolkata"}`.
