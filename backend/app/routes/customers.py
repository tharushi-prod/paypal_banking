# File: backend/app/routes/customers.py
from fastapi import APIRouter, Depends, HTTPException
from ..auth import User, require
from ..db import query
from ..masking import mask_customer

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("/{customer_id}")
def get_customer(customer_id: int, user: User = Depends(require("customers:read"))):
    rows = query("SELECT customer_id, branch_id, first_name, last_name, date_of_birth, mobile_no, email, pan_no, aadhaar_no, "
                 "address_line, city, pincode, customer_segment, kyc_status FROM customers WHERE customer_id = ?", (customer_id,))
    if not rows:
        raise HTTPException(404, "customer not found")
    row = rows[0]
    if user.scope == "own_branch" and row["branch_id"] != user.branch_id:
        raise HTTPException(403, "customer belongs to another branch")
    return mask_customer(row, user.role)
