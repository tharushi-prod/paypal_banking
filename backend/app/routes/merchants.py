# File: backend/app/routes/merchants.py
from fastapi import APIRouter, Depends, HTTPException
from ..auth import User, require
from ..db import query
from ..services.merchant_pricing import within_negotiation_limit

router = APIRouter(prefix="/merchants", tags=["merchants"])


@router.get("")
def list_merchants(user: User = Depends(require("merchants:read"))):
    return query("SELECT merchant_id, merchant_name, category, city FROM merchants ORDER BY merchant_name LIMIT 20")


@router.get("/{merchant_id}/terms")
def merchant_terms(merchant_id: int, user: User = Depends(require("merchants:terms"))):
    rows = query("SELECT mdr_rate_pct, settlement_days, contract_value, contract_start, contract_end FROM merchant_commercial_terms WHERE merchant_id = ?", (merchant_id,))
    if not rows:
        raise HTTPException(404, "terms not found")
    return {**rows[0], "within_negotiation_limit": within_negotiation_limit(rows[0]["mdr_rate_pct"])}
