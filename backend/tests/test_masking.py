# File: backend/tests/test_masking.py
import json, pathlib
from backend.app.masking import mask_customer, mask_mobile, redact_upi

SAMPLE = json.loads((pathlib.Path(__file__).parent / "fixtures" / "customers_sample.json").read_text())


def test_mobile_is_masked_for_tellers():
    assert mask_customer(SAMPLE[0], "teller")["mobile_no"] == "XXXXXX2355"


def test_compliance_sees_full_values():
    assert mask_customer(SAMPLE[1], "compliance_officer")["aadhaar_no"] == "929392177795"


def test_upi_descriptions_hide_the_counterparty_number():
    assert redact_upi("UPI/7853119858@demobank") == "UPI/XXXXXXXXXX@demobank"
