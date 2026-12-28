import re
from .common import result

HIGH_RISK = {
    'android.permission.READ_SMS': 'Can read SMS messages, including OTPs.',
    'android.permission.BIND_ACCESSIBILITY_SERVICE': 'Accessibility access can observe and control other apps.',
    'android.permission.SYSTEM_ALERT_WINDOW': 'Can draw screens over banking apps to steal input.',
    'android.permission.RECEIVE_SMS': 'Can intercept incoming SMS messages.',
    'android.permission.REQUEST_INSTALL_PACKAGES': 'Can request installation of other packages.',
}

def inspect_manifest(content: str, filename: str = 'AndroidManifest.xml') -> dict:
    text = content[:2_000_000]
    permissions = sorted(set(re.findall(r'(?:android:name|uses-permission\s+name)=["\']([^"\']+)', text)))
    found = [perm for perm in permissions if perm in HIGH_RISK]
    score = min(100, len(found) * 18 + (28 if {'android.permission.READ_SMS', 'android.permission.BIND_ACCESSIBILITY_SERVICE', 'android.permission.SYSTEM_ALERT_WINDOW'} <= set(found) else 0))
    reasons = [HIGH_RISK[p] for p in found]
    if len(found) >= 3: reasons.insert(0, 'This permission combination resembles banking/OTP malware behaviour.')
    if not reasons: reasons.append('No high-risk permissions were found in the supplied manifest text.')
    return result(score, reasons, {'filename': filename, 'permissions': permissions, 'executed': False})
