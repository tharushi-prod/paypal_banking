# File: backend/app/routes/fraud.py
from fastapi import APIRouter, Depends, HTTPException
from ..auth import User, require
from ..db import query
from ..services.aml_screening import screen
from ..services.fraud_rules import risk_score

router = APIRouter(prefix="/fraud", tags=["fraud"])


@router.get("/alerts")
def open_alerts(limit: int = 10, user: User = Depends(require("fraud:read"))):
    return query("SELECT alert_id, txn_id, risk_score, rule_triggered, alert_status, created_at FROM fraud_alerts "
                 "WHERE alert_status = 'Open' ORDER BY risk_score DESC LIMIT ?", (limit,))


@router.get("/transactions/{txn_id}/score")
def score_transaction(txn_id: int, user: User = Depends(require("fraud:read"))):
    rows = query("SELECT txn_id, amount, txn_type, channel FROM transactions WHERE txn_id = ?", (txn_id,))
    if not rows:
        raise HTTPException(404, "transaction not found")
    return {"txn_id": txn_id, "risk_score": risk_score(rows[0]), "aml_flags": screen(rows[0])}
