import sqlite3

class Search:
    def __init__(self):
        self.conn = sqlite3.connect('products.db')
        self.cur = self.conn.cursor()

    @staticmethod
    def get_input():
        userinput = input("Enter your search: ").lower()
        return userinput

    def search(self):
        search = self.get_input()

        self.cur.execute("SELECT * FROM PRODUCTS WHERE name LIKE ?", ('%' + search + '%',))
        results = self.cur.fetchall()

        if results:
            for name, stock, price, star_rating, description in results:
                print(f"Product: {name:<20} Stock: {stock:<5}  Price: {price:<10} Star Rating: {star_rating:<10} Description: {description}")
        else:
            print("Sorry, no products found!")
