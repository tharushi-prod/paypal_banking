# Architecture

```
Browser (frontend/)  --HTTP + X-Role header-->  API (backend/app/)  --SQL-->  bank_demo.db (existing)
```

## Layers
- **Frontend**: one page per business area (`js/customers.js`, `js/accounts.js`, `js/transactions.js`, `js/loans.js`, `js/fraud.js`, `js/hr.js`, `js/merchants.js`). Each calls the API through `js/api.js` and renders the fields it receives.
- **Backend**: routers in `app/routes/`, business rules in `app/services/`, role checks in `app/auth.py`, response masking in `app/masking.py`, settings in `app/config.py`.
- **Database**: the existing Demo Bank SQLite file. The backend never writes to it in this demo.

## Where personal data flows
- Customer contact and identity fields leave the database in `routes/customers.py` and `routes/kyc.py` and are shaped by `masking.mask_customer`.
- OTP and alert messages are built in `services/notification_service.py`, which needs the customer's mobile number.
- Card data is read in `routes/cards.py` and shown by `frontend/js/accounts.js`.
- Free-text transaction descriptions are returned by `routes/transactions.py`.
- Sample responses used by the UI during development are in `frontend/mock/sample_responses.json` and test data is in `backend/tests/fixtures/`.

## Where business rules live
- Fraud thresholds: `services/fraud_rules.py`. Anti-money-laundering screening: `services/aml_screening.py`.
- Loan pricing and EMI: `services/loan_pricing.py`.
- Payroll and pay-slip rules: `services/payroll.py`.
- Merchant pricing limits: `services/merchant_pricing.py`.

## Configuration
Settings and service credentials are read in `app/config.py`. Which API role may call which endpoint is defined in `app/auth.py`.
