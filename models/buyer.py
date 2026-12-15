from models.person import Person


class Buyer(Person):
    ROLE = "Buyer"

    @property
    def sellers(self):
        """Sellers this buyer has bought from (many-to-many, through Purchase)."""
        sellers = []
        for purchase in self._purchases:
            if purchase.seller not in sellers:
                sellers.append(purchase.seller)
        return sellers

    @property
    def total_balance(self):
        return round(sum(p.balance for p in self._purchases), 2)
