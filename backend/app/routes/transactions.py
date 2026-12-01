# File: backend/app/routes/transactions.py
from fastapi import APIRouter, Depends
from ..auth import User, require
from ..config import MAX_PAGE_SIZE
from ..db import query
from ..masking import FULL_PII_ROLES, redact_upi

router = APIRouter(tags=["transactions"])


@router.get("/accounts/{account_id}/transactions")
def account_transactions(account_id: int, limit: int = 10, user: User = Depends(require("transactions:read"))):
    limit = min(limit, MAX_PAGE_SIZE)
    sql = ("SELECT t.txn_id, t.txn_ts, t.txn_type, t.direction, t.amount, t.channel, t.description, t.txn_status "
           "FROM transactions t JOIN accounts a ON a.account_id = t.account_id WHERE t.account_id = ?")
    params = [account_id]
    if user.scope == "own_branch":
        sql += " AND a.branch_id = ?"
        params.append(user.branch_id)
    rows = query(sql + " ORDER BY t.txn_ts DESC LIMIT ?", params + [limit])
    if user.role not in FULL_PII_ROLES:
        for r in rows:
            r["description"] = redact_upi(r["description"])
    return rows
