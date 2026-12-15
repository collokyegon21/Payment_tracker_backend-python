"""The command-line menu. It only asks questions and prints answers."""
from models import PAYMENT_METHODS
from storage import StorageError
from tracker import Tracker
from validators import clean_amount, clean_name, clean_phone, clean_text

MENU = """
===== PayTrack =====
1. Create a purchase
2. Record a payment
3. View purchases
0. Exit
"""


def ask(prompt, cleaner):
    """Keep asking until the answer passes the check."""
    while True:
        try:
            return cleaner(input(f"{prompt}: "))
        except ValueError as error:
            print(f"  Invalid: {error}")


def money(amount):
    return f"KES {amount:,.2f}"


def create_purchase(tracker):
    print("\n--- Create a purchase ---")
    buyer_name = ask("Buyer name", clean_name)
    buyer_phone = ask("Buyer phone", clean_phone)
    seller_name = ask("Seller name", clean_name)
    seller_phone = ask("Seller phone", clean_phone)
    item = ask("Item bought", lambda v: clean_text(v, "Item name"))
    total = ask("Total price (KES)", lambda v: clean_amount(v, "Total price"))
    deposit = ask("Deposit paid (KES, 0 if none)",
                  lambda v: clean_amount(v, "Deposit", allow_zero=True))
    purchase = tracker.create_purchase(buyer_name, buyer_phone, seller_name, seller_phone,
                                       item, total, deposit)
    print(f"Purchase {purchase.id} created. Balance: {money(purchase.balance)}")


def record_payment(tracker):
    print("\n--- Record a payment ---")
    open_purchases = [p for p in tracker.purchases if p.balance > 0]
    if not open_purchases:
        print("There are no purchases with a balance.")
        return
    for p in open_purchases:
        print(f"  {p.id}. {p.item} ({p.buyer.name}) balance {money(p.balance)}")
    purchase = ask("Purchase number", tracker.get_purchase)
    amount = ask("Amount paid (KES)",
                 lambda v: purchase.check_amount(clean_amount(v, "Payment amount")))
    for number, method in enumerate(PAYMENT_METHODS, start=1):
        print(f"  {number}. {method}")
    method = ask("Payment method (number)", choose_method)
    purchase, payment = tracker.record_payment(purchase.id, amount, method)
    print(f"Payment recorded. Balance: {money(purchase.balance)} ({purchase.status})")


def choose_method(value):
    if not value.strip().isdigit() or not 1 <= int(value) <= len(PAYMENT_METHODS):
        raise ValueError(f"Enter a number from 1 to {len(PAYMENT_METHODS)}.")
    return PAYMENT_METHODS[int(value) - 1]


def view_purchases(tracker):
    if not tracker.buyers:
        print("\nNo purchases yet.")
        return
    for buyer in tracker.buyers:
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
        tracker = Tracker(storage)
    except StorageError as error:
        print(f"Cannot start: {error}")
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
                print("Please choose 0, 1, 2 or 3.")
                continue
            actions[choice](tracker)
        except (ValueError, StorageError) as error:
            print(f"Could not complete that: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return
