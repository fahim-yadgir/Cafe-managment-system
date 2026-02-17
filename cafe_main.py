menu = {
    "protien": 5000,
    "creatien": 700,
    "vitamin_d3": 500,
    "fish_oil": 500,
    "oats": 500,
    "omega_d3": 400
}

def show_menu():
    print("\n------ ProFuel Nutrition Shop ------")
    for item, price in menu.items():
        print(f"{item.title()} = {price}")

def take_order():
    total = 0

    while True:
        item = input("\nEnter item name (or 'stop' to quit): ").lower()

        if item == 'stop':
            break

        if item in menu:
            quntity = int(input("Enter quantity: "))
            cost = menu[item] * quntity
            total += cost
            print(f"Added {quntity} {item.title()} -> {cost}")
        else:
            print("Item not available!")

    return total


def main():
    show_menu()
    total_amount = take_order()

    print("\nYour total bill =", total_amount)
    print("Thank you for shopping with us!")

main()
