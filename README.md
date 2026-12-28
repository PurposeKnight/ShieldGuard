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

Load `extension/` as an unpacked extension in Chrome. Open `mock-store/index.html` to exercise the DOM scanner.

### Screenshot OCR

Screenshot analysis uses Pillow + `pytesseract` and requires the Tesseract OCR executable on the machine. Install Tesseract for Windows, then restart the backend. If the OCR executable is missing, ShieldGuard returns a clear OCR-unavailable message instead of inventing a risk score.

## Tests

```powershell
pytest
```

The analyzers are intentionally static and safe: APKs are never executed and URLs are inspected as metadata without rendering returned HTML.
