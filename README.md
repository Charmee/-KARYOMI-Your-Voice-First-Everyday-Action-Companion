# KARYOMI v2 — multilingual, voice-first action companion

This upgraded source preserves the original React + Vite frontend, Node.js voice gateway, Python/FastAPI AI service and Laravel task API scaffold. It adds a richer local-first personal organiser and optional LLM chat endpoint.

## What's included

- **AI Q&A and problem-solving:** AI Coach chat endpoint; optional OpenAI-compatible Chat Completions integration through the Python service. Without an API key, a transparent local productivity/career/learning fallback is used.
- **Five language modes:** English, Hindi, Gujarati, Marathi and Hinglish selection; browser speech recognition and speech synthesis use locale hints. Actual language availability depends on the browser/OS speech engine.
- **Daily planner:** task creation, due dates, priority sorting, today/upcoming/completed views and recurring daily/weekly/monthly tasks (a next occurrence is created when a recurring task is completed).
- **Reminders:** browser notifications while the app is open, 15-minute snooze, recurrence and follow-up flag. Browser background/push notifications are not included.
- **Career, learning and productivity coaching:** starter prompts and AI chat context.
- **Personalisation:** name, language, voice preference and goals.
- **Local profile registration/login:** PBKDF2 password hashing using Web Crypto on the device. This is a local prototype profile, not server-side authentication or a production security boundary.
- **Offline-first behaviour:** task/profile/chat data persist in localStorage; app shell is cached by a service worker. No cross-device cloud synchronisation is included; server sync requires authenticated API endpoints and deployment credentials.
- **Accessibility:** semantic labels, keyboard-operable controls, live voice status, text fallback, spoken task summaries and responsive layout.
- **Dashboard and history:** completion rate, priority breakdown, due-soon count, activity log, JSON export/import.

## Requirements

- Node.js 20+
- Python 3.10+
- PHP 8.2+ and Composer only if you want to run the Laravel API scaffold
- Modern Chrome or Edge recommended for Web Speech API features

## Quick start (Windows PowerShell)

Open four terminals from the project root (`karyomi`).

### 1. Python AI service

```powershell
cd ai-python
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
# Optional: edit .env and add OPENAI_API_KEY. Never commit this file.
uvicorn app.main:app --reload --port 8001
```

### 2. Node voice gateway

```powershell
cd voice-node
npm install
copy .env.example .env
npm run dev
```

### 3. Frontend

```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

Open `http://localhost:5173`. Register a local profile. The core task list works locally even if the Python and Node services are stopped; the AI Coach uses the configured service when available and otherwise shows built-in guidance.

### 4. Optional Laravel API scaffold

The original archive contains only a small Laravel routes/controller/model/migration scaffold, not a complete Laravel application skeleton. To use it, place these files into a fresh Laravel 11/12 app, configure PostgreSQL in `.env`, then run migrations and serve it on port 8000. The v2 frontend uses local-first task storage and does not require Laravel for its core demo flows.

## Environment

`voice-node/.env`:

```env
PORT=3001
AI_SERVICE_URL=http://127.0.0.1:8001
LARAVEL_API_URL=http://127.0.0.1:8000/api
```

`frontend/.env`:

```env
VITE_VOICE_GATEWAY_URL=http://localhost:3001
VITE_LARAVEL_API_URL=http://localhost:8000/api
```

`ai-python/.env` (optional):

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Important production limitations and security checklist

This is a deployable **prototype**, not a production-ready multi-user SaaS. Do not expose it publicly with real personal data until you add:

1. Server-side authentication (Laravel Sanctum or an equivalent), password reset, email verification, rate limiting and per-user authorization.
2. Encrypted transport (HTTPS), secure secret management, encrypted backups and a documented retention/deletion policy.
3. Authenticated, conflict-aware cloud sync API and server-side persistence. Current offline support persists data locally and caches the app shell only.
4. A production notification service (Web Push/FCM) for reliable background reminders; browser notifications currently work only while the app is running.
5. Consent and privacy notice before sending chat context/tasks to an external AI provider. Never send sensitive personal data unless the user knowingly opts in.
6. Production monitoring, audit logging, input validation, abuse prevention and backup/restore tests.

Browser speech recognition support varies. It may send audio to a browser/vendor speech service; KARYOMI does not itself record continuously or retain raw audio.

## Tests

```powershell
# Frontend production build
cd frontend
npm install
npm run build

# Python syntax check
cd ..\ai-python
python -m py_compile app\main.py

# Node syntax check
cd ..\voice-node
node --check src\server.js
```

See `docs/TEST_PLAN.md` and `docs/API.md` for manual acceptance checks and endpoints.

## KARYOMI Smart Life, Finance & Learning (v0.3)

The frontend now includes three additional modules, available from the main navigation after signing in:

### Smart Life
- Calendar event create/edit-by-delete workflow, local persistence, `.ics` export and `.ics` import (compatible with Google Calendar/Outlook import/export).
- Email composer with locally saved drafts and `mailto:` handoff to the user's configured mail application; Gmail and Outlook web shortcuts are provided.
- Home Assistant REST integration: connect using the instance URL and a Home Assistant long-lived access token, discover supported light/switch/fan/input_boolean/cover entities, and send on/off/toggle or open/close commands.

### Finance
- Manual income and expense ledger in INR, editable categories, dates and notes.
- Monthly income, expense and net cash-flow totals; category spending breakdown.
- Monthly category budgets with over-budget warnings.
- Payment reminders with browser notifications while the app is open; CSV export.

### Learning
- Create personal study plans and track completed sessions.
- AI tutor using the existing Node → Python assistant endpoint when configured, with an honest offline study-method fallback.
- Built-in programming/AI quiz with grading, explanations and saved quiz history.

### Data and integration boundaries
- These modules are local-first and store their records in browser `localStorage`. The current local profile/login is still a prototype and does not provide server-side multi-user isolation or cloud backup.
- Calendar events are stored locally and can be exchanged using `.ics`; a live Google/Microsoft Calendar OAuth connection is not included.
- Email uses `mailto:` and web shortcuts. Direct Gmail/Outlook inbox access, reading, and API sending require an OAuth application, redirect URL, provider consent and a secure backend; no email passwords are collected.
- Smart-home commands are real Home Assistant REST calls once the user supplies a reachable Home Assistant URL and token. Home Assistant must permit browser-origin CORS requests from the KARYOMI frontend. The token is stored locally in the browser; use a dedicated Home Assistant user and a trusted device.
- Finance is a manual tracker, not an automatic bank-feed integration, tax calculator, or investment adviser. Do not enter card numbers, bank passwords, or other credentials.
- Browser reminders run while KARYOMI is open. Background push notifications and service-worker scheduled reminders require a deployed push service.
- Learning progress and quizzes are local. Open-ended AI tutoring requires `OPENAI_API_KEY` in `ai-python/.env`; otherwise the tutor clearly uses an offline fallback.

## Run on Windows

1. Install Node.js 20+ and Python 3.10+.
2. Open three terminals from the project folder.
3. Frontend:
   ```powershell
   cd frontend
   npm install
   npm run dev
   ```
4. Voice gateway:
   ```powershell
   cd voice-node
   copy .env.example .env
   npm install
   npm run dev
   ```
5. Python assistant:
   ```powershell
   cd ai-python
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   copy .env.example .env
   uvicorn app.main:app --reload --port 8001
   ```
6. Open the Vite URL printed by the frontend (normally `http://localhost:5173`). Register a local profile, then open Smart Life, Finance and Learning from the navigation.

For AI-powered tutor/chat, add your own `OPENAI_API_KEY` to `ai-python/.env` and restart the Python service. Keep secrets out of source control.

### Build / verification

Run `npm run build` in `frontend` on a machine with internet access to install the declared npm packages. In the authoring environment, dependency installation timed out while fetching npm packages, so a full Vite production build could not be certified here. JSX/ES module syntax checks, Python compilation/smoke checks, Node syntax checks and ZIP integrity checks are run for this release. See `TEST_RESULTS.md`.
