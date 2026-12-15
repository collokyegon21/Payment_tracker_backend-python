"""The business logic. It never prints or asks for input."""
from models import Buyer, Payment, Purchase, Seller
from utils_functions import clean_phone


class Tracker:
    def __init__(self, storage):
        self._storage = storage
        self.buyers, self.sellers, self.purchases = storage.load()

    def create_purchase(self, buyer_name, buyer_phone, seller_name, seller_phone,
                        item, total_price, deposit):
        # A phone number identifies a person, so the same buyer or seller is reused
        buyer = self._find(self.buyers, buyer_phone) or Buyer(self._next_id(self.buyers), buyer_name, buyer_phone)
        seller = self._find(self.sellers, seller_phone) or Seller(self._next_id(self.sellers), seller_name, seller_phone)
        purchase = Purchase(self._next_id(self.purchases), buyer, seller, item, total_price, deposit)

        if buyer not in self.buyers:
            self.buyers.append(buyer)
        if seller not in self.sellers:
            self.sellers.append(seller)
        self.purchases.append(purchase)
        self._storage.save(self.buyers, self.sellers, self.purchases)
        return purchase

    def record_payment(self, purchase_id, amount, method):
        purchase = self.get_purchase(purchase_id)
        payment = Payment(len(purchase.payments) + 1, amount, method)
        purchase.add_payment(payment)
        self._storage.save(self.buyers, self.sellers, self.purchases)
        return purchase, payment

    def get_purchase(self, purchase_id):
        for purchase in self.purchases:
            if str(purchase.id) == str(purchase_id).strip():
                return purchase
        raise ValueError(f"No purchase with ID '{purchase_id}'.")

    @staticmethod
    def _find(people, phone):
        phone = clean_phone(phone)
        for person in people:
            if person.phone == phone:
                return person
        return None

    @staticmethod
    def _next_id(items):
        return max((item.id for item in items), default=0) + 1
