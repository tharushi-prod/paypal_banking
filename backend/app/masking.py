# File: backend/app/masking.py
"""Shapes personal data before it leaves the API. Which roles see full values is decided here."""
import re

FULL_PII_ROLES = {"compliance_officer", "internal_auditor"}
_UPI = re.compile(r"UPI/(\d{10})@")


def mask_mobile(v):
    return None if v is None else "X" * (len(v) - 4) + v[-4:]


def mask_email(v):
    if not v or "@" not in v:
        return v
    name, domain = v.split("@", 1)
    return name[0] + "***@" + domain


def mask_id(v):
    return None if v is None else "X" * (len(v) - 4) + v[-4:]


def mask_card(v):
    return None if v is None else "XXXX XXXX XXXX " + v[-4:]


def redact_upi(description):
    """UPI descriptions embed the counterparty mobile number."""
    return _UPI.sub("UPI/XXXXXXXXXX@", description or "")


def mask_customer(row, role):
    if role in FULL_PII_ROLES:
        return row
    out = dict(row)
    out["mobile_no"] = mask_mobile(row.get("mobile_no"))
    out["email"] = mask_email(row.get("email"))
    out["pan_no"] = mask_id(row.get("pan_no"))
    out["aadhaar_no"] = mask_id(row.get("aadhaar_no"))
    out["address_line"] = None
    out["date_of_birth"] = (row.get("date_of_birth") or "")[:4] + "-**-**"
    return out
