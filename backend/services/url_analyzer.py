import re
from urllib.parse import urlparse
from .common import result

SHORTENERS = {'bit.ly', 'tinyurl.com', 't.co', 'cutt.ly', 'rb.gy', 'is.gd'}
SUSPICIOUS_TLDS = {'.xyz', '.top', '.click', '.icu', '.buzz', '.shop'}

def analyze_url(value: str) -> dict:
    raw = value.strip()[:2048]
    parsed = urlparse(raw if '://' in raw else 'https://' + raw)
    host = (parsed.hostname or '').lower().rstrip('.')
    score, reasons = 0, []
    if parsed.scheme != 'https': score += 18; reasons.append('The link does not use HTTPS.')
    if host in SHORTENERS: score += 22; reasons.append('URL shortener hides the final destination.')
    if any(host.endswith(tld) for tld in SUSPICIOUS_TLDS): score += 18; reasons.append('The domain uses a higher-risk or frequently abused TLD.')
    if re.search(r'xn--|[\u0080-\uffff]', host): score += 30; reasons.append('The domain contains lookalike/homograph characters.')
    if host.count('.') >= 3: score += 10; reasons.append('The domain has an unusually deep subdomain chain.')
    if any(token in raw.lower() for token in ['login', 'verify', 'kyc', 'refund', 'otp']): score += 14; reasons.append('The URL contains credential or refund bait keywords.')
    if not host: score = 80; reasons = ['The value is not a valid URL.']
    if not reasons: reasons.append('No obvious static URL red flags were found; confirm the domain independently.')
    return result(score, reasons, {'safe_to_render': False, 'host': host, 'scheme': parsed.scheme, 'path': parsed.path, 'query_keys': list(__import__('urllib.parse', fromlist=['parse_qs']).parse_qs(parsed.query))})
