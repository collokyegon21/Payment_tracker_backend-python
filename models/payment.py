from datetime import date

from utils_functions import clean_amount

PAYMENT_METHODS = ["M-Pesa", "Bank", "Cash"]


class Payment:
    """One payment made towards a purchase."""

    def __init__(self, payment_id, amount, method, pay_date=None):
        self._id = payment_id
        self.amount = amount
        self.method = method
        self._date = pay_date or date.today().isoformat()

    @property
    def id(self):
        return self._id

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = clean_amount(value, "Payment amount")

    @property
    def method(self):
        return self._method

    @method.setter
    def method(self, value):
        if value not in PAYMENT_METHODS:
            raise ValueError(f"Payment method must be one of: {', '.join(PAYMENT_METHODS)}.")
        self._method = value

    @property
    def date(self):
        return self._date

    def to_dict(self):
        return {"id": self._id, "amount": self._amount, "method": self._method, "date": self._date}
