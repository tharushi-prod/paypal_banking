# File: backend/app/services/notification_service.py
"""SMS alerts and OTP messages sent to customers."""
import logging
from ..config import OTP_VALID_SECONDS, SMS_GATEWAY_TOKEN, SMS_GATEWAY_URL

logger = logging.getLogger("notifications")


def send_otp(customer: dict, otp: str) -> dict:
    logger.info(f"Sending OTP to {customer['mobile_no']} for customer {customer['customer_id']}")
    payload = {"to": customer["mobile_no"], "text": f"Your Demo Bank OTP is {otp}. Valid for {OTP_VALID_SECONDS // 60} minutes."}
    return {"url": SMS_GATEWAY_URL, "auth": SMS_GATEWAY_TOKEN, "payload": payload}


def send_low_balance_alert(customer: dict, balance: float) -> dict:
    text = f"Dear {customer['first_name']}, your balance is low: {balance:.2f}."
    return {"url": SMS_GATEWAY_URL, "auth": SMS_GATEWAY_TOKEN, "payload": {"to": customer["mobile_no"], "text": text}}
