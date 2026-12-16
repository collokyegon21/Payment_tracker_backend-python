from models import PAYMENT_METHODS
from storage import StorageError
from paymenttracker import PaymentTracker
from utils_functions import check_amount, check_name, check_phone, clean_text

MENU = """
  Payment Tracker
1. Create a purchase
2. Record a payment
3. View purchases
0. Exit
"""


def ask(prompt, cleaner):
    
    while True:
        try:
            return cleaner(input(f"{prompt}: "))
        except ValueError as error:
            print(f"  Invalid: {error}")


def money(amount):
    return f"KES {amount:,.2f}"


def create_purchase(paymenttracker):
    print("\n Create a purchase")
    buyer_name = ask("Buyer name", check_name)
    buyer_phone = ask("Buyer phone", check_phone)
    seller_name = ask("Seller name", check_name)
    seller_phone = ask("Seller phone", check_phone)
    item = ask("Item bought", lambda v: clean_text(v, "Item name"))
    total = ask("Total price (KES)", lambda v: check_amount(v, "Total price"))
    deposit = ask("Deposit paid (KES, 0 if none)",
                  lambda v: check_amount(v, "Deposit", allow_zero=True))
    purchase = paymenttracker.create_purchase(buyer_name, buyer_phone, seller_name, seller_phone,
                                       item, total, deposit)
    print(f"Purchase {purchase.id} created. Balance: {money(purchase.balance)}")


def record_payment(paymenttracker):
    print("\nRecord a payment")
    open_purchases = [p for p in paymenttracker.purchases if p.balance > 0]
    if not open_purchases:
        print("No purchase has a balance left.")
        return
    for p in open_purchases:
        print(f"  {p.id}. {p.item} ({p.buyer.name}) balance {money(p.balance)}")
    purchase = ask("Purchase number", paymenttracker.get_purchase)
    amount = ask("Amount paid (KES)",
                 lambda v: purchase.check_amount(check_amount(v, "Payment amount")))
    for number, method in enumerate(PAYMENT_METHODS, start=1):
        print(f"  {number}. {method}")
    method = ask("Payment method (number)", choose_method)
    purchase, payment = paymenttracker.record_payment(purchase.id, amount, method)
    print(f"Payment recorded. Balance: {money(purchase.balance)} ({purchase.status})")


def choose_method(value):
    if not value.strip().isdigit() or not 1 <= int(value) <= len(PAYMENT_METHODS):
        raise ValueError(f"Enter a number from 1 to {len(PAYMENT_METHODS)}.")
    return PAYMENT_METHODS[int(value) - 1]


def view_purchases(paymenttracker):
    if not paymenttracker.buyers:
        print("\nNo purchases yet.")
        return
    for buyer in paymenttracker.buyers:
        sellers = ", ".join(s.name for s in buyer.sellers)
        print(f"\nBuyer: {buyer.name} ({buyer.phone}) buys from: {sellers}")
        for p in buyer.purchases:
            print(f"  Purchase {p.id}: {p.item} from {p.seller.name}")
            print(f"    Total {money(p.total_price)} | Paid {money(p.amount_paid)} "
                  f"| Balance {money(p.balance)} | {p.status}")
            for pay in p.payments:
                print(f"      Payment {pay.id}: {money(pay.amount)} by {pay.method} on {pay.date}")
        print(f"  Total still owed by {buyer.name}: {money(buyer.total_balance)}")


def run(storage):
    try:
        tracker = PaymentTracker(storage)
    except StorageError as error:
        print(f"Can't start: {error}")
        return
    actions = {"1": create_purchase, "2": record_payment, "3": view_purchases}
    while True:
        print(MENU)
        try:
            choice = input("Choose an option: ").strip()
            if choice == "0":
                print("Goodbye.")
                return
            if choice not in actions:
                print("Pick 0, 1, 2 or 3.")
                continue
            actions[choice](tracker)
        except (ValueError, StorageError) as error:
            print(f"That didn't work: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return