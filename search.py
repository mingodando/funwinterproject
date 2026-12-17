import sqlite3

from startup import Startup

class Search:
    def __init__(self):
        self.startup = Startup()
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()


    def search(self):
        search = input("Enter your search: ")

        self.cur.execute("SELECT * FROM PRODUCTS WHERE name LIKE ?", ('%' + search + '%',))
        results = self.cur.fetchall()

        if results:
            for i, (name, stock, price, star_rating, description) in enumerate (results, start=1):
                print(
                    f"{i}. Product: {name:<20} Stock: {stock:<5}  Price: {price:<10} Star Rating: {star_rating:<10} Description: {description}")
        else:
            print("Sorry, no products found!")
