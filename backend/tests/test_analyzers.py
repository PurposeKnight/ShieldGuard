from backend.services.url_analyzer import analyze_url
from backend.services.upi_parser import analyze_upi
from backend.services.apk_inspector import inspect_manifest
from backend.services.nlp_detector import analyze_text
from backend.services.receipt_parser import parse_receipt

def test_url_shortener(): assert analyze_url('http://bit.ly/kyc')['score'] >= 30
def test_upi_mismatch(): assert analyze_upi('upi://pay?pa=shop@upi&pn=Shop%20One&am=10', 'urgent electricity refund from PowerCo')['score'] >= 20
def test_apk_combo():
    xml = ' '.join(f'<uses-permission android:name="{p}"/>' for p in ['android.permission.READ_SMS','android.permission.BIND_ACCESSIBILITY_SERVICE','android.permission.SYSTEM_ALERT_WINDOW'])
    assert inspect_manifest(xml)['score'] >= 60
def test_nlp(): assert analyze_text('CBI: account will be blocked in 2 hours, install AnyDesk')['score'] >= 60
def test_receipt(): assert parse_receipt('Thanks to StreamBox. 7 day trial. Auto-renews at ₹499.')['auto_renew']
