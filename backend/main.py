import re
import os
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from .models import SessionLocal, Scan, Subscription
from .services.url_analyzer import analyze_url
from .services.upi_parser import analyze_upi
from .services.apk_inspector import inspect_manifest
from .services.nlp_detector import analyze_text
from .services.receipt_parser import parse_receipt
from .services.dark_pattern import scan_dom
from .services.screenshot_analyzer import analyze_screenshot

app = FastAPI(title='ShieldGuard API', version='1.0.0')
app.add_middleware(CORSMiddleware, allow_origins=[os.getenv('SHIELDGUARD_FRONTEND_ORIGIN', '*')], allow_methods=['*'], allow_headers=['*'])
class TextRequest(BaseModel): text: str = Field(min_length=1, max_length=10000)
class UPIRequest(TextRequest): accompanying_text: str = Field(default='', max_length=10000)
class DomSnapshot(BaseModel):
    url: str = Field(default='', max_length=2048)
    title: str = Field(default='', max_length=500)
    text: str = Field(default='', max_length=30000)
    controls: list[str] = Field(default_factory=list, max_length=500)
def save(kind, data, preview):
    with SessionLocal() as db: db.add(Scan(kind=kind, verdict=data['verdict'], score=data['score'], input_preview=preview[:300])); db.commit()
    return data
@app.get('/api/health')
def health(): return {'status': 'ok', 'service': 'ShieldGuard'}
@app.post('/api/analyze/url')
def url(req: TextRequest): return save('url', analyze_url(req.text), req.text)
@app.post('/api/analyze/upi')
def upi(req: UPIRequest): return save('upi', analyze_upi(req.text, req.accompanying_text), req.text)
@app.post('/api/analyze/message')
def message(req: TextRequest): return save('message', analyze_text(req.text), req.text)
@app.post('/api/analyze/apk')
async def apk(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(('.apk', '.xml')): raise HTTPException(400, 'Only .apk or AndroidManifest.xml files are supported')
    data = await file.read()
    if len(data) > 10_000_000: raise HTTPException(413, 'File too large')
    return save('apk', inspect_manifest(data.decode('utf-8', errors='ignore'), file.filename), file.filename)
@app.post('/api/analyze/screenshot/{kind}')
async def screenshot(kind: str, file: UploadFile = File(...)):
    allowed = {'message', 'url', 'upi', 'receipt', 'dark'}
    if kind not in allowed: raise HTTPException(400, 'Unsupported screenshot analysis type')
    if file.content_type not in {'image/png', 'image/jpeg', 'image/webp'}: raise HTTPException(415, 'Upload a PNG, JPEG, or WebP screenshot')
    data = await file.read()
    if len(data) > 8_000_000: raise HTTPException(413, 'Screenshot must be smaller than 8 MB')
    try: return analyze_screenshot(kind, data)
    except RuntimeError as exc: raise HTTPException(503, str(exc)) from exc
@app.post('/api/analyze/receipt')
def receipt(req: TextRequest):
    parsed = parse_receipt(req.text)
    with SessionLocal() as db:
        existing = db.query(Subscription).filter_by(merchant=parsed['merchant'], renewal_date=parsed['billing_date'], amount=parsed['renewal_amount']).first()
        if not existing: db.add(Subscription(merchant=parsed['merchant'], renewal_date=parsed['billing_date'], amount=parsed['renewal_amount'], source_text=req.text[:20000])); db.commit()
    return parsed
@app.post('/api/analyze/dark-patterns')
def dark_patterns(snapshot: DomSnapshot):
    return scan_dom(snapshot.model_dump())
@app.get('/api/scans')
def scans():
    with SessionLocal() as db: return [{'id': s.id, 'kind': s.kind, 'verdict': s.verdict, 'score': s.score, 'created_at': s.created_at.isoformat()} for s in db.query(Scan).order_by(Scan.id.desc()).limit(20)]
@app.get('/api/subscriptions')
def subscriptions():
    with SessionLocal() as db: return [{'id': s.id, 'merchant': s.merchant, 'renewal_date': s.renewal_date, 'amount': s.amount} for s in db.query(Subscription).order_by(Subscription.renewal_date)]

@app.get('/api/cancellation/{merchant}')
def cancellation(merchant: str):
    directory = {
        'streambox': {'url': 'https://example.com/account/subscription', 'email': 'support@example.com'},
        'default': {'url': None, 'email': None},
    }
    key = re.sub(r'[^a-z0-9]', '', merchant.lower())
    return directory.get(key, directory['default'])
