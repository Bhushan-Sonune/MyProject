class Res:
    def __init__(self):
        self.menu = {
            "pasta": 70,
            "magiee": 50,
            "noodles": 60,
            "sandwitch": 50
        }

    def show_menu(self):
        print("\nWelcome to #@ Restaurant")
        print("Menu:")
        for item, price in self.menu.items():
            print(f"{item}: {price} Rs")

    def take_order(self):
        payable_amount = 0
        while True:
            order = input("\nEnter your order: ").strip().lower()
            if order in self.menu:
                print(f"You ordered: {order} - {self.menu[order]} Rs")
                payable_amount += self.menu[order]
                print(f"Running Total: {payable_amount} Rs")
            else:
                print(f"'{order}' is not in our menu.")

            next_order = input("Do you want to order anything else? (yes/no): ").strip().lower()
            if next_order != "yes":
                break

        print(f"\nTotal amount to pay: {payable_amount} Rs")
        print("Thank you for visiting!")

# Run the program
r = Res()
r.show_menu()
r.take_order()

    
