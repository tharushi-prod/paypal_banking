# File: backend/app/main.py
from fastapi import FastAPI
from .routes import accounts, cards, customers, fraud, hr, kyc, loans, merchants, reports, transactions

app = FastAPI(title="Demo Bank API")
for r in (customers, kyc, accounts, cards, transactions, loans, fraud, hr, merchants, reports):
    app.include_router(r.router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
