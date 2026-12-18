import sqlite3

class Cart:
    def __init__(self):
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()
        self.cart_items = []

    def list_all(self):
        self.cur.execute("SELECT * FROM products")
        results = self.cur.fetchall()

        return results

    @staticmethod
    def ask_for_product():
        product_number = input("Product number: ")
        return product_number

    def look_for_product(self, results):
        product_number = int(self.ask_for_product()) - 1
        product = results[product_number]
        product_name = self.cur.execute(f"SELECT name FROM products WHERE name = '{product[0]}'").fetchone()
        print(product)
        print(product_name)

        return product_name

    def add_to_cart(self, product_name):
        self.cart_items.append(product_name)