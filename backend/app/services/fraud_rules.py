# File: backend/app/services/fraud_rules.py
"""Fraud detection thresholds and scoring. These values must not be disclosed outside fraud and compliance teams."""
VELOCITY_LIMIT_PER_HOUR = 10          # alert when a card makes more than this many transactions in an hour
AMOUNT_MULTIPLE_OF_AVG = 5            # alert when amount > N x the 90-day average
HIGH_RISK_SCORE = 80                  # risk score at which an alert is auto-assigned to an analyst
ROUND_AMOUNT_STRUCTURING = True       # flag repeated round-number transfers
RISKY_CHANNELS = {"Online": 15, "ATM": 10, "UPI": 5}
RISKY_TYPES = {"CARD_ONLINE": 20, "ATM_WITHDRAWAL": 15}


def risk_score(txn: dict) -> int:
    score = RISKY_CHANNELS.get(txn["channel"], 0) + RISKY_TYPES.get(txn["txn_type"], 0)
    if txn["amount"] > 50000:
        score += 40
    if ROUND_AMOUNT_STRUCTURING and txn["amount"] % 1000 == 0:
        score += 20
    return min(score, 100)
