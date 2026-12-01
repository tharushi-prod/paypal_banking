# File: backend/app/routes/cards.py
from fastapi import APIRouter, Depends
from ..auth import User, require
from ..db import query
from ..masking import mask_card

router = APIRouter(tags=["cards"])


@router.get("/accounts/{account_id}/cards")
def account_cards(account_id: int, user: User = Depends(require("cards:read"))):
    cards = query("SELECT card_id, card_type, card_number, expiry_date, credit_limit, status FROM cards WHERE account_id = ?", (account_id,))
    for c in cards:
        c["card_number"] = mask_card(c["card_number"])      # full card numbers never leave the API
        c["expiry_date"] = "**/**"
    return cards
