from io import BytesIO
from .common import result
from .nlp_detector import analyze_text
from .url_analyzer import analyze_url
from .upi_parser import analyze_upi
from .receipt_parser import parse_receipt
from .dark_pattern import scan_dom

def extract_text(data: bytes) -> tuple[str, float]:
    try:
        from PIL import Image
        import pytesseract
        image = Image.open(BytesIO(data)).convert('RGB')
        ocr = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT, config='--psm 6')
        words, confidences = [], []
        for word, confidence in zip(ocr['text'], ocr['conf']):
            if word.strip():
                words.append(word)
                try:
                    if float(confidence) >= 0: confidences.append(float(confidence))
                except (TypeError, ValueError): pass
        if not words: return '', 0.0
        return ' '.join(words), round(sum(confidences) / max(len(confidences), 1) / 100, 2)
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
