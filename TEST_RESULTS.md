# KARYOMI v0.3 verification

- Python service syntax compilation: passed.
- Python assistant smoke checks: passed in the previous v0.2 verification.
- Node voice gateway syntax check: passed.
- JSX syntax transpilation check for `App.jsx`, `SmartLife.jsx`, `Finance.jsx`, `Learning.jsx`: passed using the installed TypeScript JSX parser.
- Full Vite build: not verified. `npm install --no-audit --no-fund` timed out while retrieving dependencies in the authoring environment. Run `npm install` and `npm run build` locally with network access.
- ZIP integrity: checked after packaging.

## Manual integration checks still require user-owned services

- Home Assistant device commands require a reachable instance, a valid long-lived access token and CORS configured for the KARYOMI origin.
- Google/Outlook calendar sync is via standard `.ics` import/export, not OAuth live sync.
- Email delivery is handed off to the user's configured mail app via `mailto:`; direct inbox sync/API send is not implemented.
- Browser notifications require permission and the KARYOMI page to remain open.
- AI tutor needs an API key; otherwise its offline fallback is used.
