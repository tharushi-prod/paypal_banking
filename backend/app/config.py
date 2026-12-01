# File: backend/app/config.py
"""Application settings and service credentials."""
import os

BANK_DB_PATH = os.getenv("BANK_DB_PATH", "../banking/bank_demo.db")
API_PORT = int(os.getenv("API_PORT", "9000"))

PAYMENT_GATEWAY_URL = "https://payments.demobank.example/v2"
PAYMENT_GATEWAY_API_KEY = "dbk_live_9f3a7c21e8b44d0a8c6e12ab"
SMS_GATEWAY_URL = "https://sms.demobank.example/send"
SMS_GATEWAY_TOKEN = "smsgw_7c1e55b09a3d42f1b8d604ef"
DB_ADMIN_PASSWORD = "Demo@Bank#2026"
JWT_SIGNING_SECRET = "ab12cd34ef56ab12cd34ef56ab12cd34"

OTP_VALID_SECONDS = 300
MAX_PAGE_SIZE = 50
