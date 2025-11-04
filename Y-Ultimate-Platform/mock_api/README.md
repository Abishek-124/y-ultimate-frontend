Y-Ultimate-Platform — Local development instructions

Overview

This is a static frontend (HTML/CSS/JS) for the Y-Ultimate coaching platform plus a small mock FastAPI backend under `mock_api/` used for local testing. The mock API returns sample JSON used by the UI (stats, children, reports, exports, etc.).

Quick start (Linux)

1) Create and activate a virtualenv (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2) Install the mock API dependencies:

```bash
pip install -r mock_api/requirements.txt
```

3) Start the mock API (serves on http://127.0.0.1:8000):

```bash
uvicorn mock_api.main:app --app-dir . --host 0.0.0.0 --port 8000
```

4) Serve the frontend (static files) locally on port 8080 (from repo root):

```bash
python3 -m http.server 8080 --directory .
# or use your preferred static server
```

5) Open the site in your browser:

http://127.0.0.1:8080/pages/coach-dashboard.html

Switching to a real backend

- Edit `js/config.js` and change the `API_BASE` constant to your production backend base URL (for example: `https://api.example.org/api`).
- Make sure the real backend implements the same endpoints or update the frontend endpoints to match your backend API.

Notes & Testing

- The mock API includes endpoints for reports export and children export (CSV/PDF) to simulate downloads.
- The app stores `coachId` and `coachName` in localStorage. `js/main.js` will fetch `/api/coach/profile` when `coachName` isn't present to populate the navbar.
- Removal of a child is mocked via POST `/api/child/{id}/remove` and will redirect back to the children list in the UI.

Next steps

- Run a headless smoke test across pages (not included by default). If you want, I can add a Playwright or Puppeteer script to automatically check pages and return console logs.

If you want me to point the frontend at a real backend, provide the API base URL and I will update `js/config.js` and run a verification pass.
