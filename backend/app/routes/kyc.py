# File: backend/app/routes/kyc.py
from fastapi import APIRouter, Depends
from ..auth import User, require
from ..db import query
from ..masking import FULL_PII_ROLES, mask_id
from ..services.kyc_service import check_document

router = APIRouter(prefix="/customers", tags=["kyc"])


@router.get("/{customer_id}/kyc")
def get_kyc(customer_id: int, user: User = Depends(require("kyc:read"))):
    docs = query("SELECT d.doc_type, d.doc_number, d.doc_status, d.verified_on FROM kyc_documents d "
                 "JOIN customers c ON c.customer_id = d.customer_id WHERE d.customer_id = ? "
                 + ("AND c.branch_id = ?" if user.scope == "own_branch" else ""),
                 (customer_id, user.branch_id) if user.scope == "own_branch" else (customer_id,))
    for d in docs:
        d["format_ok"] = check_document(d["doc_type"], d["doc_number"])
        if user.role not in FULL_PII_ROLES:
            d["doc_number"] = mask_id(d["doc_number"])
    return docs
