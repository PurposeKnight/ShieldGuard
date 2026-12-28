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

## Free backend hosting

The repository includes [`render.yaml`](./render.yaml) and [`backend/Dockerfile`](./backend/Dockerfile). Create a free Render Web Service from this repository using the Blueprint; the container installs Tesseract OCR and exposes the API health check at `/api/health`. Set `VITE_API_URL` in the frontend host to the deployed API URL plus `/api`.

### Vercel frontend

In Vercel, import this repository and set **Root Directory** to `frontend`. The included [`frontend/vercel.json`](./frontend/vercel.json) handles the Vite build. Add this environment variable in Vercel Project Settings:

```text
VITE_API_URL=https://<your-backend-host>/api
```

After deployment, set the backend's `SHIELDGUARD_FRONTEND_ORIGIN` to the exact Vercel URL so browser requests are allowed by CORS. Do not use `localhost` in the Vercel environment.

Load `extension/` as an unpacked extension in Chrome. Open `mock-store/index.html` to exercise the DOM scanner.

### Screenshot OCR

Screenshot analysis uses Pillow + `pytesseract` and requires the Tesseract OCR executable on the machine. Install Tesseract for Windows, then restart the backend. If the OCR executable is missing, ShieldGuard returns a clear OCR-unavailable message instead of inventing a risk score.

## Tests

```powershell
pytest
```

The analyzers are intentionally static and safe: APKs are never executed and URLs are inspected as metadata without rendering returned HTML.
