# File: backend/app/services/payroll.py
"""Payroll rules: gross pay, provident fund and bonus payout. HR administration only."""
PF_EMPLOYEE_PCT = 12
PF_EMPLOYER_PCT = 12
BONUS_PAYOUT_MONTH = 3
SALARY_REVISION_CAP_PCT = 15


def monthly_gross(base_salary: float, annual_bonus: float) -> float:
    return round(base_salary / 12 + annual_bonus / 12, 2)


def pf_deduction(base_salary: float) -> float:
    return round(base_salary / 12 * PF_EMPLOYEE_PCT / 100, 2)
