from urllib.parse import parse_qs, urlparse
from .common import result

def analyze_upi(value: str, accompanying_text: str = '') -> dict:
    if not value.lower().startswith('upi://pay'):
        return result(70, ['This is not a recognised UPI payment intent.'], {'valid': False})
    query = parse_qs(urlparse(value).query)
    fields = {key: vals[0][:300] for key, vals in query.items() if vals}
    score, reasons = 0, []
    if not fields.get('pa'):
        score += 35; reasons.append('The payment address (VPA) is missing.')
    if fields.get('am') and float(fields['am'].replace(',', '') or 0) > 50000:
        score += 12; reasons.append('The amount is unusually high for a pasted intent.')
    if any(word in (fields.get('tn', '') + ' ' + accompanying_text).lower() for word in ['collect', 'refund fee', 'urgent']):
        score += 28; reasons.append('Payment note uses suspicious collect, refund-fee, or urgency phrasing.')
    claimed = accompanying_text.lower()
    payee = fields.get('pn', '').lower()
    if payee and claimed and not any(part in claimed for part in payee.split() if len(part) > 3):
        score += 22; reasons.append('The claimed merchant in the message does not resemble the payee name in the intent.')
    if not reasons: reasons.append('Required UPI fields look structurally consistent; verify the payee in your banking app.')
    return result(score, reasons, {'valid': True, 'fields': fields})
