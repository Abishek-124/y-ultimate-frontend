# Y-Ultimate Platform

Comprehensive front-end template for the Y-Ultimate project (community youth ultimate frisbee platform). This repository contains static HTML/CSS/JS pages that power the public site, dashboards for different user roles, and a small mock API used during development.

This README documents the features per user role, how to run and test the project locally, what was recently changed (directory/path fixes, logout and responsiveness improvements), and recommended next steps.

---

## Table of contents

- Project overview
- User roles & features
  - Coach
  - Parent
  - Volunteer
  - Sponsor
  - Tournament Admin / Organizer
  - Player
- Project structure
- How to run locally (quick start)
- Testing / smoke checks performed
- Recent changes made in this branch
- Next steps and recommendations
- License & credits

---

## Project overview

The Y-Ultimate Platform repository contains static pages and client-side logic for a youth coaching and tournament management platform. The pages live in `pages/` and reference assets under `css/`, `js/`, and `images/`.

The project is organized to be served from a static web server (e.g., `python -m http.server` from the repository root) and optionally talk to a backend API (configured in `js/config.js` via `API_BASE`).

## User roles & features

Below are the primary user roles implemented in the UI and their main features/options.

- Coach
  - Dashboard: `pages/coach-dashboard.html`
  - Features:
    - Overview & stats: upcoming sessions, weekly attendance, children tracked, home visits.
    - Quick actions: mark attendance (`attendance.html`), LSAS assessment (`assessment.html`), view children (`children-list.html`), log home visits (`home-visits.html`), view reports (`reports.html`).
    - Charts: Attendance trend and LSAS progress (Chart.js required).
    - Notifications: bell icon with dropdown powered by shared `refreshNotifications()` in `js/main.js`.
    - Sign out: `Sign Out` button (toggled by `js/main.js`) clears localStorage and redirects to `index.html`.

- Parent
  - Dashboard: `pages/parent-dashboard.html`
  - Features:
    - Child selector & profile overview.
    - Charts: attendance trend and LSAS per child.
    - Coach remarks, recent attendance list.
    - Quick access to child's data and historical performance.

- Volunteer
  - Dashboard: `pages/volunteer-dashboard.html`
  - Features:
    - Update live scores (modal), mark attendance for tournaments, view statistics.
    - Attendance modal with player lists and bulk actions (mark all present / clear).
    - Score update modal to set scores and statuses for ongoing matches.
    - Sign out button included and wired to `signOut()`.

- Sponsor
  - Dashboard: `pages/sponsor-dashboard.html`
  - Features:
    - Overview of sponsored children, average attendance, LSAS averages, and program distribution charts.
    - Search/filter sponsored children and a modal to view child progress.
    - Sign out button available.

- Tournament Admin / Organizer
  - Dashboard: `pages/tournament-dashboard.html`
  - Features:
    - Tournament analytics: active tournaments, registered teams, matches today, active players.
    - Charts: tournament status, teams per tournament, monthly activity.
    - Quick actions: create tournament, add team, schedule match, view reports.
    - Profile dropdown includes a Logout link wired to `signOut()`.

- Player
  - Dashboard: `pages/player.html`
  - Features:
    - Player profile header, quick stats, available tournaments, and performance charts.
    - Join tournament interaction and charts for goals/assists and spirit scores.

Shared behavior across roles
- Notifications: refreshed by `js/main.js` (refresh every 30s by default).
- Auth state: stored in `localStorage` using keys such as `authToken`, `displayName`, `coachName`, etc. `js/main.js` exposes `signOut()` and `updateSignInState()` to manage UI state.
- Alerts: small utilities `showSuccess()` and `showError()` live in `js/config.js` to show dismissible alerts.

## Project structure

Top-level (relevant):

- `pages/` — HTML pages to serve (homepage, dashboards, pages)
- `css/` — stylesheets (global `style.css`, `coach-style.css`, `tournament-dashboard.css`, images/icons)
- `js/` — client-side scripts (main.js, config.js, per-page scripts)
- `images/` — site images used by pages
- `mock_api/` — small Flask/FastAPI mock server (if used during development)

## How to run locally (quick start)

1. From the repository root serve the `pages/` directory with a simple static server (recommended for development):

```bash
# from repository root
python3 -m http.server --directory pages 8000
```

2. Open your browser to http://localhost:8000/index.html to view the site.

3. To test dashboards that rely on localStorage/auth state, open the browser console and set a few keys, e.g.:

```js
localStorage.setItem('authToken','dev');
localStorage.setItem('coachName','Test Coach');
localStorage.setItem('displayName','Test User');
```

Then refresh a dashboard page. The Sign Out button should appear and function.

## Testing / smoke checks performed

I performed static inspections and fixed several issues. You can run a quick smoke test locally (these are the same checks I used):

1. Serve `pages/` and exercise key pages (curl returns `200`):

```bash
# example: check a few pages
for p in index.html coach-dashboard.html parent-dashboard.html volunteer-dashboard.html sponsor-dashboard.html tournament-dashboard.html player.html login.html; do
  curl -s -o /dev/null -w "%{http_code} %{url_effective}\n" http://localhost:8000/$p
done
```

2. Simulate sign-in, then click Sign Out in the UI. Expected: localStorage keys cleared, success alert shown, redirect to `index.html`.

3. Responsive checks: open DevTools and switch to small-phone sizes (360×640). Key changes made to `css/coach-style.css` make cards, buttons, and tables more compact for narrow viewports.

## Recent changes in this branch (what I fixed)

- Fixed incorrect/absolute image paths in `css/style.css` that pointed to a local absolute path (replaced with `../images/cover-image.jpg`).
- Fixed incorrect internal links in several pages (e.g., `spirit-scoring.html` → `spirit.html`, `live-scoring.html` → `live-scores.html`).
- Added or ensured a `Sign Out` UI element is present in dashboards and wired the `signOut()` function (in `js/main.js`) to redirect to `index.html` after clearing auth keys.
- Added compact/mobile CSS rules in `css/coach-style.css` to better support very small screens (smaller padding, condensed buttons and table cells).
- Tuned `js/main.js` to expose `signOut()` and `updateSignInState()` and to attach the `logoutBtn` click handler where applicable.

If you need a separate commit message for these changes, I can split them into smaller commits (e.g., `fix: image paths`, `feat: signout button + handler`, `style: mobile compact rules`).

## Notes about backend/API

- The frontend expects an API base (if used) in `js/config.js` as `API_BASE` (default: `http://localhost:8000/api`). Many pages use `fetchData()` which calls that API. If you don't have a backend running, the pages fall back to local placeholder values or display empty lists.

## Next steps & recommendations

1. Final automated smoke test: run a headless browser test (Puppeteer/Playwright) to open each page, click Sign Out, and assert redirects — I can add a small Playwright test suite if you want.
2. Run a link-checker to detect any leftover broken internal links.
3. Consider centralizing the header/nav into an include (server-side include or simple templating) to avoid duplicated markup and keep Sign Out wiring consistent.
4. If you plan to connect a backend, ensure `API_BASE` in `js/config.js` is set correctly and CORS is enabled on the API.

## How to contribute

- Fork the repo, create a feature branch, make changes, and open a PR.
- Keep changes small and focus each PR on a single purpose (fix, feature, or style).
- Run the smoke checks above before opening a PR.

---

If you want, I can now:

- run an automated link-check across all `pages/` and report 404s; or
- create a Playwright smoke-test script that opens each key page and validates UI flows like Sign Out; or
- split the changes into smaller commits with descriptive messages.

Tell me which of the above you'd like next and I'll proceed.
# Y-Ultimate — Frontend (UI) Documentation

This repository contains the static frontend for the Y‑Ultimate coaching platform (HTML, CSS, JS, static assets). The UI implements coach-facing screens: dashboard, children list, child profile, attendance, assessments, reports, home visits and notifications. The frontend is backend‑agnostic: all network requests go through a single configuration file so you can point the app at a mock or a real FastAPI backend.

This README explains the frontend structure, how to run the mock API used for local testing, and what a FastAPI backend should implement (API contract, response shapes, auth & CORS tips) so you can replace the mock quickly.

## Quick links
- Pages: `Y-Ultimate-Platform/pages/`
- Styles: `Y-Ultimate-Platform/css/coach-style.css`
- Scripts: `Y-Ultimate-Platform/js/` (central config + page scripts)
- Mock API: `Y-Ultimate-Platform/mock_api/` (FastAPI app used for local testing)

## What the UI provides
- Centralized API layer: all calls go through `js/config.js` (`API_BASE` + `fetchData()`), so swapping backends is a single change.
- Dynamic tables and charts: pages contain tbody placeholders; page scripts populate DOM from API JSON.
- Notifications: a navbar dropdown with a dynamic badge and preview; a full `notifications.html` page with filters and actions.
- Exports: CSV/PDF export UI that calls backend export endpoints and triggers downloads.
- Remove child: single-action remove flow (confirmation modal + POST) on the child profile.
- Responsive layout and accessibility improvements (aria attributes, alt text, keyboard-friendly controls).

## File layout (important files)
- `Y-Ultimate-Platform/pages/` — static HTML pages (dashboard, children-list, notifications, child-profile, attendance, assessment, reports, home-visits, etc.)
- `Y-Ultimate-Platform/js/config.js` — set `API_BASE` and use `fetchData(endpoint, method, data, raw)` to call the backend.
- `Y-Ultimate-Platform/js/main.js` — global helpers: coach profile population, sign out, and `refreshNotifications()`.
- `Y-Ultimate-Platform/js/*.js` — page-specific scripts (dashboard.js, children-list.js, notifications.js, etc.).
- `Y-Ultimate-Platform/css/coach-style.css` — theme variables, responsive rules, notification badge styles.
- `Y-Ultimate-Platform/mock_api/main.py` — minimal FastAPI mock used during development to provide sample JSON and exports.

## Run locally (recommended development flow)

1) Start the mock FastAPI backend (optional, but useful for end-to-end checks):

```bash
# from repository root
. .venv/bin/activate    # if you use the provided virtualenv
uvicorn mock_api.main:app --app-dir ./Y-Ultimate-Platform --host 0.0.0.0 --port 8000
```

2) Serve the static frontend (any static server). Example:

```bash
# from repository root
python3 -m http.server 8081 --directory .
# open http://127.0.0.1:8081/Y-Ultimate-Platform/pages/coach-dashboard.html
```

3) Open the pages in your browser. With the mock API running on `http://127.0.0.1:8000`, the UI will fetch sample data automatically.

## Swap to a real FastAPI backend (guide)
When you're ready to replace the mock with a production FastAPI backend, follow these steps:

1) Implement the API endpoints described below in FastAPI. Keep routes and JSON shapes compatible with the frontend (or update the frontend to match).

2) Enable CORS for the frontend origin in FastAPI:

```py
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8081"],  # adjust to your frontend origin
    allow_credentials=True,
    allow_methods=["GET","POST","PUT","DELETE","OPTIONS"],
    allow_headers=["*"],
)
```

3) If the real backend requires authentication, the frontend `fetchData()` helper can be extended to attach an Authorization header from localStorage (token). Example:

```js
// js/config.js
const token = localStorage.getItem('authToken');
const headers = { 'Content-Type': 'application/json' };
if (token) headers['Authorization'] = `Bearer ${token}`;
// pass headers to fetch
```

4) Update `API_BASE` in `Y-Ultimate-Platform/js/config.js` to the real API base (e.g. `https://api.example.org/api`). The UI calls endpoints relative to that base.

## Recommended API contract (endpoints + example responses)
These are the endpoints the frontend currently expects. You can adapt names, but match the JSON shapes or update the frontend accordingly.

- GET /coach/profile?coach_id={id}
  - response: { id, name, email, role, avatar_url }

- GET /coach/stats?coach_id={id}
  - response: { total_children, avg_attendance, assessments_done, home_visits, upcoming_sessions }

- GET /coach/notifications?coach_id={id}&limit={n}
  - response (preview): [ { id, type, message, time, action_url?, read? } ]

- GET /coach/notifications?coach_id={id}&all=true
  - response: full array (used to compute unread counts)

- PUT /coach/notifications/{id}/read  (or POST), body: { read: true }
  - response: 200/204

- GET /coach/children?coach_id={id}
  - response: [ { id, name, dob, community, status, last_visit, lsas_score } ]

- GET /child/{id}
  - response: { id, name, dob, parent, attendance: [...], lsas_history: [...], visits: [...] }

- POST /child/{id}/remove
  - body: { reason?: string }
  - response: { success: true }

- GET /coach/children/export?format=csv|pdf
  - response: binary file (Content-Type: text/csv or application/pdf)

- GET /coach/reports/{report_name}
  - response: JSON data for charts (labels, datasets) or a CSV depending on endpoint

Notes on fields:
- `action_url` (optional): if present, the notification preview item links to this path (can be absolute or relative).
- `read` (optional boolean): if present, the UI calculates unread count by filtering items where read === false; otherwise it uses total length as a fallback.

Pagination and filtering: endpoints may accept `limit`, `offset`, `from_date`, `to_date`, `type` etc. The frontend currently uses `limit` for preview and `all=true` for full lists; extend as needed.

## FastAPI implementation tips
- Keep endpoints restful and return consistent JSON shapes.
- Use Pydantic models for responses so the frontend gets well-typed data.
- Add CORS middleware as shown above.
- Add endpoints for exports that return `StreamingResponse` with correct Content-Type and Content-Disposition headers.
- Add a lightweight `/notifications/unread_count` if you want to avoid fetching the whole list frequently.

## Testing / smoke tests
- I can add a Playwright test suite (optional). Tests would:
  - open the dashboard, assert stats widgets contain numbers,
  - click the notification bell, assert dropdown shows items and badge reflects unread count,
  - click "See all notifications" and assert navigation to notifications page,
  - open children list and assert exports trigger a download response from the mock API.

Local run example for tests (if Playwright is added):

```bash
# install and run playwright tests (example)
npm install
npx playwright test
```

## Debugging tips
- If pages show empty tables, open browser DevTools Network tab and verify the API calls (check `API_BASE` and the request path).
- If CORS errors appear, configure `CORSMiddleware` on the FastAPI side.
- If export downloads are blank, check the response headers and ensure `fetch()` is used with `response.blob()` and then downloaded.

## Troubleshooting common issues
- Port already in use: if `python -m http.server` or `uvicorn` fails with address-in-use, pick another port (e.g. 8081, 8001) or shut down the conflicting process.
- Relative links: the frontend uses relative fallbacks (e.g. `./notifications.html`) so pages served from subfolders resolve correctly. If you deploy to a different base path, consider converting links to absolute paths or set a `BASE_PATH` variable.

## Contributing
- Make small, focused PRs that explain UI behavior changes and include a screenshot for visual changes.
- When adding a new endpoint make sure to update `js/*.js` page scripts or `js/config.js` if needed.

---

If you'd like, I can now:
- add a small Playwright smoke-test suite and run it against the mock API, or
- update `js/config.js` with a real FastAPI URL and adapt auth headers if you provide the backend details.

Tell me which you'd prefer and I'll proceed.
