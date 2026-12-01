# File: backend/app/routes/loans.py
from fastapi import APIRouter, Depends, HTTPException
from ..auth import User, require
from ..db import query
from ..services.loan_pricing import effective_rate, emi

router = APIRouter(tags=["loans"])


@router.get("/customers/{customer_id}/loans")
def customer_loans(customer_id: int, user: User = Depends(require("loans:read"))):
    sql = ("SELECT l.loan_id, p.product_name, l.principal, l.interest_rate_pct, l.tenure_months, l.loan_status "
           "FROM loans l JOIN loan_products p ON p.product_id = l.product_id WHERE l.customer_id = ?")
    params = [customer_id]
    if user.scope == "own_branch":
        sql += " AND l.branch_id = ?"
        params.append(user.branch_id)
    rows = query(sql, params)
    score = query("SELECT MAX(score) AS s FROM credit_scores WHERE customer_id = ?", (customer_id,))[0]["s"] or 650
    for r in rows:
        r["effective_rate_pct"] = effective_rate(r["interest_rate_pct"], score)
    return rows


@router.get("/loans/{loan_id}/emi")
def loan_emi(loan_id: int, user: User = Depends(require("loans:read"))):
    rows = query("SELECT principal, interest_rate_pct, tenure_months FROM loans WHERE loan_id = ?", (loan_id,))
    if not rows:
        raise HTTPException(404, "loan not found")
    r = rows[0]
    return {"loan_id": loan_id, "emi": emi(r["principal"], r["interest_rate_pct"], r["tenure_months"])}
