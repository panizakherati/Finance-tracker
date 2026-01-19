from datetime import datetime
from typing import Dict

def validate(transaction: Dict):
    keys = ["date", "amount", "type", "category", "description"]
    for k in keys :
        if k not in transaction: raise ValueError(f"Missing {k}")
    datetime.strptime(transaction["date"], "%Y-%m-%d")
    if transaction["amount"] <= 0: raise ValueError("amount > 0")
    if transaction["type"] not in ["expense", "income"]: raise ValueError("type invalid")
    if not transaction["category"].strip() or not transaction["description"].strip():
        raise ValueError("empty category/description")

tx = {
    "date": "2026-01-14",
    "amount": 50.0,
    "type": "expense",
    "category": "food",
    "description": "Lunch"
}

validate(tx)
print("OK", tx)
