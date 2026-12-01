# File: backend/app/auth.py
"""Who may call which endpoint. The role comes from the X-Role header (demo only; production uses signed tokens)."""
from dataclasses import dataclass
from typing import Optional
from fastapi import Header, HTTPException

ROLE_PERMISSIONS = {
    "teller": {"customers:read", "accounts:read", "cards:read", "transactions:read", "reports:read"},
    "branch_manager": {"customers:read", "accounts:read", "cards:read", "transactions:read", "loans:read", "hr:read", "reports:read"},
    "loan_officer": {"customers:read", "kyc:read", "accounts:read", "loans:read"},
    "credit_risk_analyst": {"loans:read", "reports:read"},
    "compliance_officer": {"customers:read", "kyc:read", "accounts:read", "cards:read", "transactions:read", "fraud:read", "reports:read"},
    "fraud_analyst": {"transactions:read", "fraud:read", "merchants:read", "cards:read", "accounts:read"},
    "hr_manager": {"hr:read", "hr:salary"},
    "merchant_relations_manager": {"merchants:read", "merchants:terms", "reports:read"},
    "data_analyst": {"reports:read"},
    "internal_auditor": {"customers:read", "kyc:read", "accounts:read", "cards:read", "transactions:read", "loans:read",
                         "fraud:read", "hr:read", "hr:salary", "merchants:read", "merchants:terms", "reports:read"},
}
BRANCH_SCOPED_ROLES = {"teller", "branch_manager", "loan_officer"}


@dataclass
class User:
    role: str
    branch_id: Optional[int]
    scope: str            # "own_branch" or "all"


def require(permission: str):
    def dependency(x_role: str = Header(...), x_branch: Optional[int] = Header(None)) -> User:
        if x_role not in ROLE_PERMISSIONS:
            raise HTTPException(401, "unknown role")
        if permission not in ROLE_PERMISSIONS[x_role]:
            raise HTTPException(403, f"role '{x_role}' may not call this endpoint")
        scope = "own_branch" if x_role in BRANCH_SCOPED_ROLES else "all"
        if scope == "own_branch" and x_branch is None:
            raise HTTPException(400, "X-Branch header required for branch-level roles")
        return User(role=x_role, branch_id=x_branch, scope=scope)
    return dependency
