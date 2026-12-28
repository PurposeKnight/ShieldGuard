from typing import Literal

Verdict = Literal['Safe', 'Caution', 'High Risk']

def result(score: int, reasons: list[str], details: dict | None = None) -> dict:
    score = max(0, min(100, score))
    verdict: Verdict = 'High Risk' if score >= 65 else 'Caution' if score >= 30 else 'Safe'
    return {'verdict': verdict, 'score': score, 'reasons': reasons[:4], 'details': details or {}}
