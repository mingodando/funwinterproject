import sqlite3
import difflib

from startup import Startup
from cart import Cart

class Search:
    def __init__(self):
        self.startup = Startup()
        self.cart = Cart()
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()

    def main(self):
        self.print_products()

    def searchfunc(self):
        search = input("Enter your search: ")
        query = ("SELECT name, stock, price, starrating, description "
        "FROM PRODUCTS WHERE name LIKE ?")

        self.cur.execute(query, ('%' + search + '%',))
        results = self.cur.fetchall()

        if not results:
            words = {word
                     for (name,) in self.cur.execute("SELECT name FROM PRODUCTS")
                     for word in name.lower().split()}
            fixed = " ".join(
                (difflib.get_close_matches(word, words, n=1) or [word])[0]
                for word in search.lower().split()
            )
            self.cur.execute(query, ('%' + fixed + '%',))
            results = self.cur.fetchall()
        return results

    def print_products(self):
        results = self.searchfunc()
        if results:
            for i, (name, stock, price, star_rating, description) in enumerate(results, start=1):
                print(f"{i}. Product: {name:<20} Stock: {stock:<5} Price: {str(price):<10} "
                      f"Star Rating: {str(star_rating):<10} Description: {description}")
            self.cart.main(results)
            return len(results) > 1
        else:
            print("Sorry, no products found!")
            return False

    def main_listall(self):
        userinput = self.startup.buy_or_nah()
        if userinput == "1":
            product_number = self.cart.ask_for_product()
            userinput = self.startup.purchase_or_nah()
            if userinput == "1":
                results = self.cart.list_all()
                product_name = self.cart.look_for_product(results, product_number)
                self.cart.add_to_cart(product_name)
                print(f"Product added to cart! {self.cart.cart_items}")