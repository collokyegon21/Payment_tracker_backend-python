"""Saves and loads everything as JSON. Objects are linked by their IDs."""
import json
from pathlib import Path

from models import Buyer, Payment, Purchase, Seller

DEFAULT_PATH = Path(__file__).resolve().parent / "data" / "data.json"


class StorageError(Exception):
    pass


class Storage:
    def __init__(self, path=DEFAULT_PATH):
        self.path = Path(path)

    def save(self, buyers, sellers, purchases):
        data = {
            "buyers": [b.to_dict() for b in buyers],
            "sellers": [s.to_dict() for s in sellers],
            "purchases": [p.to_dict() for p in purchases],
        }
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        except OSError as error:
            raise StorageError(f"Could not save data: {error}") from error

    def load(self):
        """Return three lists: buyers, sellers, purchases."""
        if not self.path.exists():
            return [], [], []
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            buyers = {d["id"]: Buyer(d["id"], d["name"], d["phone"]) for d in raw["buyers"]}
            sellers = {d["id"]: Seller(d["id"], d["name"], d["phone"]) for d in raw["sellers"]}
            purchases = []
            for d in raw["purchases"]:
                # the saved IDs tell us which buyer and seller each purchase belongs to
                purchase = Purchase(d["id"], buyers[d["buyer_id"]], sellers[d["seller_id"]],
                                    d["item"], d["total_price"], d["deposit"], d["start_date"])
                for p in d["payments"]:
                    purchase.add_payment(Payment(p["id"], p["amount"], p["method"], p["date"]))
                purchases.append(purchase)
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise StorageError(f"Could not read {self.path.name}: {error!r}") from error
        return list(buyers.values()), list(sellers.values()), purchases
