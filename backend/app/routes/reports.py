# File: backend/app/routes/reports.py
from fastapi import APIRouter, Depends
from ..auth import User, require
from ..db import query

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/volume-by-branch")
def volume_by_branch(user: User = Depends(require("reports:read"))):
    sql = ("SELECT b.branch_name, COUNT(*) AS txn_count, ROUND(SUM(t.amount), 2) AS total_amount FROM transactions t "
           "JOIN accounts a ON a.account_id = t.account_id JOIN branches b ON b.branch_id = a.branch_id")
    params = []
    if user.scope == "own_branch":
        sql += " WHERE a.branch_id = ?"
        params.append(user.branch_id)
    return query(sql + " GROUP BY b.branch_id ORDER BY total_amount DESC", params)
