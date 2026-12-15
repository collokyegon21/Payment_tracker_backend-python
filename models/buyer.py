from models.person import Person


class Buyer(Person):
    

    @property
    def sellers(self):
       
       
        sellers = []
        for purchase in self._purchases:
            if purchase.seller not in sellers:
                sellers.append(purchase.seller)
        return sellers

    @property
    def total_balance(self):
        return round(sum(p.balance for p in self._purchases), 2)
