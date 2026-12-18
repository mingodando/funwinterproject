from search import Search
from startup import Startup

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
        self.search = Search()
        self.startup = Startup()

    def main(self):
        print("Available Options:")
        for choice in CHOICES:
            print(choice, end="    ")

        print("\n")

        userinput = self.startup.get_input()
        if userinput == "1":
            self.search.main()
            continueornah = self.startup.continue_or_nah()
            while continueornah == "1":
                self.search.main()
                continueornah = self.startup.continue_or_nah()
        elif userinput == "2":
            self.startup.list_all()


if __name__ == "__main__":
    main_app = Main()
    main_app.main()