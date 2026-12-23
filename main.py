from search import Search
from startup import Startup
from cart import Cart

#Products:
PRODUCTS = [
    "1. 4080",
    "2. 4090",
    "3. 5070",
    "4. 5080",
    "5. 5090",
    "6. Ryzen 7 9800X3D",
    "7. Ryzen 9 9900X3D",
    "8. Ryzen 9 7950X3D",
    "9. Ryzen 9 7900X",
    "10. Ryzen 9 7950X",
]

CHOICES = [
    "1. Search",
    "2. Show all Products",
    "3. View Cart",
    "4. Checkout",
    "5. Exit"
]

class Main:
    def __init__(self):
        self.cart = Cart()
        self.search = Search(self.cart)
        self.startup = Startup()

    @staticmethod
    def intromain():
        print("Available Options:")
        for choice in CHOICES:
            print(choice, end="    ")

        print("\n")

    def main(self):
        self.intromain()

        userinput = self.startup.get_input()
        if userinput == "1":
            self.search.main()
            continueornah = self.startup.continue_or_nah()
            while continueornah == "1":
                self.main()
        elif userinput == "2":
            results = self.startup.list_all()
            self.cart.main(results)
            continueornah = self.startup.continue_or_nah()
            while continueornah == "1":
                results = self.startup.list_all()
                self.cart.main(results)
                continueornah = self.startup.continue_or_nah()
        elif userinput == "3":
            cart =self.cart.view_cart()
            print(f"Products in your cart: {cart}")
        elif userinput == "5":
            exit()

if __name__ == "__main__":
    main_app = Main()
    while True:
        main_app.main()