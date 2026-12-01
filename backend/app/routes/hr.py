# File: backend/app/routes/hr.py
from fastapi import APIRouter, Depends, HTTPException
from ..auth import User, require
from ..db import query
from ..services.payroll import monthly_gross

router = APIRouter(prefix="/employees", tags=["hr"])


@router.get("/{employee_id}")
def get_employee(employee_id: int, user: User = Depends(require("hr:read"))):
    rows = query("SELECT employee_id, full_name, email, phone, role_title, department, branch_id, hire_date FROM employees WHERE employee_id = ?", (employee_id,))
    if not rows:
        raise HTTPException(404, "employee not found")
    return rows[0]


@router.get("/{employee_id}/salary")
def get_salary(employee_id: int, user: User = Depends(require("hr:salary"))):
    rows = query("SELECT base_salary, annual_bonus, pf_account_no, effective_from FROM employee_salary WHERE employee_id = ?", (employee_id,))
    if not rows:
        raise HTTPException(404, "salary record not found")
    r = rows[0]
    return {**r, "monthly_gross": monthly_gross(r["base_salary"], r["annual_bonus"])}
