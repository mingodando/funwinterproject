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

