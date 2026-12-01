# File: backend/app/services/loan_pricing.py
"""Loan pricing: credit-score based rate adjustment and EMI."""
PRIME_SCORE = 750
SUBPRIME_SCORE = 600
PRIME_DISCOUNT_PCT = 0.5
SUBPRIME_PREMIUM_PCT = 1.5
MAX_FOIR = 0.5            # fixed obligations to income ratio allowed for approval


def effective_rate(base_rate_pct: float, credit_score: int) -> float:
    if credit_score >= PRIME_SCORE:
        return round(base_rate_pct - PRIME_DISCOUNT_PCT, 2)
    if credit_score < SUBPRIME_SCORE:
        return round(base_rate_pct + SUBPRIME_PREMIUM_PCT, 2)
    return base_rate_pct


def emi(principal: float, annual_rate_pct: float, months: int) -> float:
    r = annual_rate_pct / 1200
    if r == 0:
        return round(principal / months, 2)
    return round(principal * r * (1 + r) ** months / ((1 + r) ** months - 1), 2)
