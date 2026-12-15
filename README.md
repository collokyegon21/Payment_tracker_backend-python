Payment Tracker is an App for tracking payments on things bought on hire purchase, like a phone on Lipa Mdogo Mdogo, Land or a even a car.

You record the purchase, then record each payment and the app works out the balance. Everything is saved in a JSON file.

Features:

1. Creating a purchase with a buyer, a seller, an item, the total price and a deposit
2. Recording payments (M-Pesa, Bank or Cash) and seeing the balance go down
3. Viewing all purchases with their payments and how much is still owed
4. Data saved automatically after every change

If you type a phone number that already exists, the same buyer or seller is reused. Wrong input like a negative amount or a payment bigger than the balance is rejected and you are asked again.

How to run the app:
Open your terminal in the project folder and run python3 main.py

- For One to many relationship: its between Purchase and Payment. One purchase can have many payments. A buyer can also have many purchases.

- For Many to Many relationship, its between Buyer and Seller. They are linked through Purchase, so one buyer can buy from many sellers and one seller can sell to many buyers.

- CLI : Numbered menu, prompts that repeat until the input is valid, error messages.

- Encapsulation: Attributes are private (\_name, \_amount, \_payments). Properties and setters validate change

- Inheritance: Buyer and Seller inherit from Person
