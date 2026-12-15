from models.person import Person


class Seller(Person):
    

    @property
    def buyers(self):
       
        buyers = []
        for purchase in self._purchases:
            if purchase.buyer not in buyers:
                buyers.append(purchase.buyer)
        return buyers

    @property
    def total_balance(self):
        return round(sum(p.balance for p in self._purchases), 2)
