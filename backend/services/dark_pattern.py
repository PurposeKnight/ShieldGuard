import re

RULES = {
    'false_urgency': re.compile(r'only\s+\d+\s+left|ends?\s+in|hurry|limited\s+time|last\s+chance', re.I),
    'confirm_shaming': re.compile(r'no,?\s+i\s+(?:prefer|would rather)|i\s*\'d rather|paying full price', re.I),
    'basket_sneaking': re.compile(r'insurance|warranty|donation|tip|protection plan|add-on', re.I),
}

def scan_dom(snapshot: dict) -> dict:
    text = ' '.join(str(v) for v in snapshot.values() if isinstance(v, (str, list)))[:30000]
    findings = []
    for tactic, pattern in RULES.items():
        matches = pattern.findall(text)
        if matches:
            findings.append({'tactic': tactic, 'matches': len(matches), 'explanation': {
                'false_urgency': 'A timer or scarcity claim may pressure a rushed purchase.',
                'confirm_shaming': 'The decline option uses guilt or embarrassment to steer acceptance.',
                'basket_sneaking': 'An optional add-on appears to be bundled into the checkout flow.',
            }[tactic]})
    prices = [float(value.replace(',', '')) for value in re.findall(r'(?:₹|INR|Rs\.?)[ ]?([\d,]+(?:\.\d{1,2})?)', text, re.I)]
    return {'findings': findings, 'clean_checkout_estimate': min(prices) if prices else None, 'score': min(100, len(findings) * 25), 'safe_to_purchase': not findings}
