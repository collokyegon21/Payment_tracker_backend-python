from datetime import date

from utils_functions import clean_amount, clean_text


class Purchase:
    """One hire purchase between a buyer and a seller.

    One purchase has many payments (one-to-many). Because a purchase links one
    buyer to one seller, a buyer can deal with many sellers and a seller with
    many buyers (many-to-many).
    """

    def __init__(self, purchase_id, buyer, seller, item, total_price, deposit=0, start_date=None):
        total_price = clean_amount(total_price, "Total price")
        deposit = clean_amount(deposit, "Deposit", allow_zero=True)
        if deposit > total_price:
            raise ValueError("Deposit cannot be more than the total price.")

        self._id = purchase_id
        self._buyer = buyer
        self._seller = seller
        self._item = clean_text(item, "Item name")
        self._total_price = total_price
        self._deposit = deposit
        self._start_date = start_date or date.today().isoformat()
        self._payments = []

        buyer.add_purchase(self)
        seller.add_purchase(self)

    @property
    def id(self):
        return self._id

    @property
    def buyer(self):
        return self._buyer

    @property
    def seller(self):
        return self._seller

    @property
    def item(self):
        return self._item

    @property
    def total_price(self):
        return self._total_price

    @property
    def deposit(self):
        return self._deposit

    @property
    def start_date(self):
        return self._start_date

    @property
    def payments(self):
        return list(self._payments)

    @property
    def amount_paid(self):
        return round(self._deposit + sum(p.amount for p in self._payments), 2)

    @property
    def balance(self):
        return round(self._total_price - self.amount_paid, 2)

    @property
    def status(self):
        return "Fully paid" if self.balance <= 0 else "In progress"

    def check_amount(self, amount):
        """Return the amount if it can be paid, otherwise raise ValueError."""
        if self.balance <= 0:
            raise ValueError("This purchase is already fully paid.")
        if amount > self.balance:
            raise ValueError(f"Payment is more than the balance of KES {self.balance:,.2f}.")
        return amount

    def add_payment(self, payment):
        self.check_amount(payment.amount)
        self._payments.append(payment)

    def to_dict(self):
        return {
            "id": self._id,
            "buyer_id": self._buyer.id,
            "seller_id": self._seller.id,
            "item": self._item,
            "total_price": self._total_price,
            "deposit": self._deposit,
            "start_date": self._start_date,
            "payments": [p.to_dict() for p in self._payments],
        }
