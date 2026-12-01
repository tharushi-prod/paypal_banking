# File: backend/app/routes/accounts.py
from fastapi import APIRouter, Depends
from ..auth import User, require
from ..db import query

router = APIRouter(tags=["accounts"])


@router.get("/customers/{customer_id}/accounts")
def customer_accounts(customer_id: int, user: User = Depends(require("accounts:read"))):
    sql = "SELECT account_id, account_no, account_type, balance, status, opened_on, branch_id FROM accounts WHERE customer_id = ?"
    params = [customer_id]
    if user.scope == "own_branch":
        sql += " AND branch_id = ?"
        params.append(user.branch_id)
    return query(sql, params)
