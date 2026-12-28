from io import BytesIO
import os
import shutil
from .common import result
from .nlp_detector import analyze_text
from .url_analyzer import analyze_url
from .upi_parser import analyze_upi
from .receipt_parser import parse_receipt
from .dark_pattern import scan_dom

def extract_text(data: bytes) -> tuple[str, float]:
    try:
        from PIL import Image, ImageOps
        import pytesseract
        executable = shutil.which('tesseract')
        if not executable:
            for candidate in (r'C:\Program Files\Tesseract-OCR\tesseract.exe', r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'):
                if os.path.exists(candidate): executable = candidate; break
        if not executable: raise RuntimeError('Tesseract OCR executable was not found. Install Tesseract or use the hosted Docker deployment.')
        pytesseract.pytesseract.tesseract_cmd = executable
        image = Image.open(BytesIO(data)).convert('RGB')
        image = ImageOps.autocontrast(ImageOps.grayscale(image.resize((image.width * 2, image.height * 2))))
        candidates = []
        for mode in ('--psm 6', '--psm 11'):
            ocr = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT, config=mode)
            words, confidences = [], []
            for word, confidence in zip(ocr['text'], ocr['conf']):
                if word.strip():
                    words.append(word)
                    try:
                        if float(confidence) >= 0: confidences.append(float(confidence))
                    except (TypeError, ValueError): pass
            if words: candidates.append((' '.join(words), sum(confidences) / max(len(confidences), 1), len(words)))
        if not candidates: return '', 0.0
        text, confidence, _ = max(candidates, key=lambda candidate: candidate[1] * candidate[2])
        return text, round(confidence / 100, 2)
    except ImportError as exc:
        raise RuntimeError('OCR dependencies are not installed. Install Pillow, pytesseract, and the Tesseract binary.') from exc
    except Exception as exc:
        raise RuntimeError(f'Could not read this screenshot: {exc}') from exc

def analyze_screenshot(kind: str, data: bytes) -> dict:
    text, confidence = extract_text(data)
    if not text.strip(): return {'status': 'no_text', 'ocr_text': '', 'ocr_confidence': confidence, 'message': 'No readable text was found. Try a sharper screenshot with the text fully visible.'}
    if kind == 'message': analysis = analyze_text(text)
    elif kind == 'url': analysis = analyze_url(text.strip())
    elif kind == 'upi': analysis = analyze_upi(text)
    elif kind == 'receipt': analysis = parse_receipt(text)
    elif kind == 'dark': analysis = scan_dom({'text': text})
    else: analysis = analyze_text(text)
    return {'status': 'ok', 'ocr_text': text[:10000], 'ocr_confidence': confidence, 'analysis': analysis}
