# File: backend/app/services/merchant_pricing.py
"""Merchant pricing limits. Commercial terms are confidential to merchant relations."""
MDR_FLOOR_PCT = 0.4
MDR_CEILING_PCT = 2.5
DEFAULT_SETTLEMENT_DAYS = 2
VOLUME_DISCOUNT_THRESHOLD = 5_000_000


def within_negotiation_limit(mdr_pct: float) -> bool:
    return MDR_FLOOR_PCT <= mdr_pct <= MDR_CEILING_PCT
