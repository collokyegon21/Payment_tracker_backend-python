from models.person import Person


class Seller(Person):
    ROLE = "Seller"

    @property
    def buyers(self):
        """Buyers who bought from this seller (many-to-many, through Purchase)."""
        buyers = []
        for purchase in self._purchases:
            if purchase.buyer not in buyers:
                buyers.append(purchase.buyer)
        return buyers

    @property
    def total_balance(self):
        return round(sum(p.balance for p in self._purchases), 2)
