# API

All calls need the `X-Role` header (and `X-Branch` for branch-level roles). Base path `/api`.

| Method and path | Permission | Returns |
|---|---|---|
| GET `/customers/{id}` | customers:read | Customer profile |
| GET `/customers/{id}/kyc` | kyc:read | KYC documents |
| GET `/customers/{id}/accounts` | accounts:read | Accounts and balances |
| GET `/accounts/{id}/cards` | cards:read | Cards on an account |
| GET `/accounts/{id}/transactions` | transactions:read | Recent transactions |
| GET `/customers/{id}/loans` | loans:read | Loans with the effective rate |
| GET `/loans/{id}/emi` | loans:read | EMI for a loan |
| GET `/fraud/alerts` | fraud:read | Open fraud alerts |
| GET `/fraud/transactions/{id}/score` | fraud:read | Risk score for a transaction |
| GET `/employees/{id}` | hr:read | Employee profile |
| GET `/employees/{id}/salary` | hr:salary | Salary and bonus |
| GET `/merchants` | merchants:read | Merchant list |
| GET `/merchants/{id}/terms` | merchants:terms | Commercial terms |
| GET `/reports/volume-by-branch` | reports:read | Transaction volume per branch |
