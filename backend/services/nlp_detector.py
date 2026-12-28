import re
from .common import result

RULES = [
    (r'account\s+(?:will be )?blocked|suspend(?:ed)?|within\s+\d+\s+hours?', 28, 'Artificial urgency: threatens account loss on a short deadline.'),
    (r'\b(?:cbi|trai|customs|income tax|kyc|police|rbi)\b', 24, 'Authority impersonation: invokes a government or financial authority.'),
    (r'\b(?:anydesk|teamviewer|quick ?support|remote access)\b', 32, 'Remote-access software is requested; never share control of your device.'),
    (r'click|verify|update|refund|prize|otp|pan|kyc', 12, 'Contains common phishing or credential-harvesting language.'),
]

def analyze_text(text: str) -> dict:
    clean = text.strip()[:10000]
    score, reasons = 0, []
    for pattern, weight, reason in RULES:
        if re.search(pattern, clean, re.I):
            score += weight
            reasons.append(reason)
    if not reasons:
        reasons.append('No strong social-engineering patterns were found in this text.')
    return result(score, reasons, {'characters': len(clean), 'matched_rules': len(reasons) - (1 if not score else 0)})
