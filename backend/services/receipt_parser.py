import re
from datetime import date, timedelta

def parse_receipt(text: str) -> dict:
    clean = text[:20000]
    merchant = re.search(r'(?:merchant|from|thanks to)\s*[:\-]?\s*([A-Za-z][A-Za-z &.-]{2,40})', clean, re.I)
    amount = re.search(r'(?:₹|INR|Rs\.?)[ ]?([\d,]+(?:\.\d{1,2})?)', clean, re.I)
    duration = re.search(r'(\d+)\s*[- ]?(?:day|month|week)', clean, re.I)
    renewal = re.search(r'(?:renews?|renewal|charged)[^₹\d]{0,25}(?:₹|INR|Rs\.?)[ ]?([\d,]+(?:\.\d{1,2})?)', clean, re.I)
    auto = bool(re.search(r'auto[- ]?renew|recurring|e-?mandate|subscription will renew', clean, re.I))
    days = int(duration.group(1)) if duration else 30
    renewal_date = date.today() + timedelta(days=days)
    return {'merchant': merchant.group(1).strip() if merchant else 'Unknown merchant', 'amount': amount.group(1) if amount else None, 'trial_days': days, 'auto_renew': auto, 'renewal_amount': renewal.group(1) if renewal else amount.group(1) if amount else None, 'billing_date': renewal_date.isoformat(), 'warning_48h': (renewal_date - date.today()).days <= 2}
