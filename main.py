from search import Search

#Products:
PRODUCTS = [
    "1. 4080",
    "2. 4090",
    "3. 5070",
    "4. 5080",
    "5. 5090",
    "6. Ryzen 9 9800X3D",
    "7. Ryzen 9 7900X3D",
    "8. Ryzen 9 7950X3D",
    "9. Ryzen 9 7900X",
    "10. Ryzen 9 7950X",
]

class Main:
    def __init__(self):
        self.search = Search()

    def run(self):
        print("Available Products:")
        for product in PRODUCTS:
            print(product)

        self.search.search()

if __name__ == "__main__":
    main_app = Main()
    main_app.run()