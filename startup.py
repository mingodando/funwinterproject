import sqlite3

class Startup:
    def __init__(self):
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()

    def main(self):
        pass

    @staticmethod
    def get_input():
        userinput = input("Enter your choice: ").lower()
        return userinput

    def list_all(self):
        self.cur.execute("SELECT * FROM products")
        results = self.cur.fetchall()

        for i, (name, stock, price, star_rating, description) in enumerate(results, start=1):
            print(f"{i}. Product: {name:<20} Stock: {stock:<5} Price: {str(price):<10} "
                  f"Star Rating: {str(star_rating):<10} Description: {description}")
        return results

    @staticmethod
    def buy_or_nah():
        userinput = input("1. Buy 2. Nah: ")
        if userinput != "1" and userinput != "2":
            print("Invalid input. Please enter 1 or 2.")
            return Startup.buy_or_nah()
        return userinput

    @staticmethod
    def purchase_or_nah():
        userinput = input("1. Add to cart? 2. Nah: ")
        if userinput != "1" and userinput != "2":
            print("Invalid input. Please enter 1 or 2.")
            return Startup.purchase_or_nah()
        return userinput

    @staticmethod
    def continue_or_nah():
        userinput = input("1. Continue? 2. Nah: ")
        if userinput != "1" and userinput != "2":
            print("Invalid input. Please enter 1 or 2.")
            return Startup.continue_or_nah()
        return userinput

    @staticmethod
    def checkout_or_nah():
        userinput = input("1. Checkout? 2. Nah: ")
        if userinput != "1" and userinput != "2":
            print("Invalid input. Please enter 1 or 2.")
            return Startup.checkout_or_nah()
        return userinput