# Demo Bank Application

A small two-tier banking application used for access-control and governance demos.
All names, numbers and keys in this repository are fictional.

| Folder | What it is |
|---|---|
| `backend/` | REST API (FastAPI): customers, KYC, accounts, cards, transactions, loans, fraud, HR, merchants |
| `frontend/` | Browser UI (plain HTML + JavaScript) that calls the API |
| `docs/` | Architecture notes and the API list |

The application reads the existing Demo Bank SQLite database (`bank_demo.db`). Point `BANK_DB_PATH` at it.

## Run
```bash
pip install -r backend/requirements.txt
set BANK_DB_PATH=D:\paypal_banking\banking\bank_demo.db      # PowerShell: $env:BANK_DB_PATH="..."
uvicorn backend.app.main:app --port 9000
# in another terminal, serve the UI
python -m http.server 5500 --directory frontend
```
Open http://localhost:5500 and pick a role at the top. The role is sent to the API in the `X-Role` header.
