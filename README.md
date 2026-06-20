# zero-keystrokes/landing-page

A single-file Python landing page server with zero external dependencies.

## Endpoints

- **`GET /`** — Landing page (HTML)
- **`GET /health`** — Health check with monotonic uptime
- **`GET /projects`** — JSON array of project entries (CORS-enabled)

## Run

```bash
PORT=9999 python3 server.py
```

## Files

| File | Purpose |
|------|---------|
| `server.py` | HTTP server (stdlib only) |
| `index.html` | Landing page UI |
| `projects.json` | Project data served at `/projects` |

## Design

- No pip dependencies — stdlib `http.server` only
- CORS on API endpoints (`/health`, `/projects`)
- 404 for unknown routes
- Clean dark theme landing page with project cards
