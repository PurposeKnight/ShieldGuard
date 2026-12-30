# ShieldGuard

Consumer Protection & Anti-Fraud Suite: a FastAPI threat-analysis backend, React dashboard, and Manifest V3 dark-pattern scanner.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
uvicorn backend.main:app --reload --port 8001

cd frontend
npm install
npm run dev
```

Open `http://localhost:5173/` to use the dashboard. The frontend includes a responsive dashboard with focused checkers for suspicious messages, links, UPI payment requests, Android apps, receipts, and dark patterns.

### Dashboard features

- **Dashboard**: Start a safety check, see recent activity, and review high-risk findings.
- **Scam checks**: Paste evidence or upload a supported screenshot/APK for static analysis.
- **Subscriptions**: Extract renewal dates and amounts from receipts and prepare cancellation requests.
- **Dark-pattern guard**: Analyze checkout screenshots and try the local test store with the browser extension.
- **History**: Review recent analysis results and risk scores.
- **Settings**: Configure local-only mode, compact dashboard display, and reset browser preferences. Settings are stored only in the current browser's local storage.

The dashboard is designed to work in offline fallback mode when the API is unavailable. It never executes uploaded files or opens submitted links.

## Free backend hosting

The repository includes [`render.yaml`](./render.yaml) and [`backend/Dockerfile`](./backend/Dockerfile). Create a free Render Web Service from this repository using the Blueprint; the container installs Tesseract OCR and exposes the API health check at `/api/health`. Set `VITE_API_URL` in the frontend host to the deployed API URL plus `/api`.

### Vercel frontend

In Vercel, import this repository and set **Root Directory** to `frontend`. The included [`frontend/vercel.json`](./frontend/vercel.json) handles the Vite build. Add this environment variable in Vercel Project Settings:

```text
VITE_API_URL=https://<your-backend-host>/api
```

After deployment, set the backend's `SHIELDGUARD_FRONTEND_ORIGIN` to the exact Vercel URL so browser requests are allowed by CORS. Do not use `localhost` in the Vercel environment.

Every push to the connected Vercel branch triggers a new deployment. The production frontend needs `VITE_API_URL` set to the deployed backend URL plus `/api`; the backend needs `SHIELDGUARD_FRONTEND_ORIGIN` set to the exact deployed frontend URL.

Load `extension/` as an unpacked extension in Chrome. Open `mock-store/index.html` to exercise the DOM scanner.

### Screenshot OCR

Screenshot analysis uses Pillow + `pytesseract` and requires the Tesseract OCR executable on the machine. Install Tesseract for Windows, then restart the backend. If the OCR executable is missing, ShieldGuard returns a clear OCR-unavailable message instead of inventing a risk score.

## Tests

```powershell
pytest
```

The analyzers are intentionally static and safe: APKs are never executed and URLs are inspected as metadata without rendering returned HTML.
