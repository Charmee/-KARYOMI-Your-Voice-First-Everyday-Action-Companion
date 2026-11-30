# KARYOMI v2 acceptance test plan

## Automated/static checks
- `python -m py_compile ai-python/app/main.py`
- `node --check voice-node/src/server.js`
- `cd frontend && npm install && npm run build`

## Manual acceptance checks
1. Open the frontend in Chrome/Edge and register a local profile with an 8+ character password.
2. Refresh the page; profile session, tasks and preferences should remain in local browser storage.
3. Add a task with a due date, priority and recurrence; verify it appears in the planner.
4. Mark a recurring task complete; verify the next occurrence is created.
5. Snooze a task; verify its due time moves 15 minutes forward.
6. Enable browser notifications and test a task due in the next minute while the page remains open.
7. Switch between English, Hindi, Gujarati, Marathi and Hinglish; verify the selected locale is passed to browser speech recognition/synthesis.
8. Use text entry when speech recognition is unavailable.
9. Open AI Coach; verify local fallback works with the AI service offline.
10. Start the Python service and Node gateway; verify `/health`, `/v1/chat` and `/api/assistant/chat`.
11. Set `OPENAI_API_KEY` in the Python environment and verify provider-backed responses. Do not commit the key.
12. Disconnect the network; verify the app shell (after first visit) and local tasks remain usable.
13. Export a JSON backup, clear test data, import the backup and verify tasks/history restore.
14. Test keyboard navigation and visible focus on buttons, inputs and navigation tabs.

## Known boundaries
- The local profile is not server-side identity. Do not treat it as production authentication.
- Local data does not sync between devices or browsers. The reconnect indicator is informational; authenticated sync is a future backend integration.
- Browser notifications require the page to remain open; service-worker push is not implemented.
- Speech language support depends on browser and installed/system speech services.

## v0.3 module checks

### Smart Life
- Create an event with title/start/end/location and confirm it remains after refresh.
- Export calendar to `.ics`; import that file and verify the event is restored.
- Save an email draft, reload, edit it, and use the mailto handoff with a test address.
- With Home Assistant configured, connect, select a light/switch/fan/input_boolean and test on/off; test cover open/close. Confirm failure messages for an invalid URL/token.

### Finance
- Add income and expense entries for the current month and verify income, expense and net totals.
- Set category budget; add expenses and verify progress/over-budget state.
- Add a payment reminder, grant browser notifications and test a due reminder while the app is open.
- Export CSV and verify columns and rows.

### Learning
- Create a study plan, complete sessions and verify progress.
- Start quiz, answer all questions, submit and verify score/explanations persist in history.
- Test AI tutor with Python service/API key; test fallback with provider unavailable.
