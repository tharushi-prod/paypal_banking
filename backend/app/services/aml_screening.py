# File: backend/app/services/aml_screening.py
"""Anti-money-laundering screening rules (compliance and fraud teams only)."""
CASH_REPORTING_LIMIT = 1_000_000      # cash transactions at or above this amount are reported
STRUCTURING_BAND = (900_000, 999_999) # amounts just below the limit are suspicious
WATCHLIST_COUNTRIES = ["XX", "YY"]


def screen(txn: dict) -> list:
    flags = []
    if txn["amount"] >= CASH_REPORTING_LIMIT:
        flags.append("cash_reporting_limit")
    if STRUCTURING_BAND[0] <= txn["amount"] <= STRUCTURING_BAND[1]:
        flags.append("possible_structuring")
    return flags
