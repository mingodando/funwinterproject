import sqlite3

from startup import Startup

class Cart:
    def __init__(self):
        self.startup = Startup()
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()
        self.cart_items = []

    def list_all(self):
        self.cur.execute("SELECT * FROM products")
        results = self.cur.fetchall()

        return results

    def main(self, results):
        userinput = self.startup.buy_or_nah()
        if userinput == "1":
            product_name = None
            while product_name is None:
                product_number = self.ask_for_product()
                product_name = self.look_for_product(results, product_number)
            userinput = self.startup.purchase_or_nah()
            if userinput == "1":
                self.add_to_cart(product_name)
                print(f"Product added to cart! {self.cart_items}")

    @staticmethod
    def ask_for_product():
        product_number = input("Product number: ")
        return product_number

    def look_for_product(self, results, product_number):
        if int(product_number) <= len(results):
            product = results[int(product_number) -1 ]
            product_name = self.cur.execute(f"SELECT name FROM products WHERE name = '{product[0]}'").fetchone()
        else:
            print("Invalid product number.")
            return None

        return product_name

    def add_to_cart(self, product_name):
        self.cart_items.append(product_name)

    def view_cart(self):
        return self.cart_items