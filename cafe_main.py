menu = {
    "protien":5000,
    "creatien":700,
    "vitamin_D3":800,
    "fish_oil":500,
    "oats":500,
    "omega_D3":400,
}

print("Welcome tp our _____ shop")
print("Protien = 5000 \n Creatien = 700 \n Vitamin_D3 = 800 \n Fish_oil = 500 \n Oats = 500 \n Omega_D3 = 400")

total_order = 0

item1 = input("select item 1 : ").lower()

if item1 in menu:
    print(f" Your selected item is {item1.capitalize()}")
    total_order += menu[item1]
else:
    print("This item is not available in our shop ")

item2 = input("select item 2 : ").lower()

if item2 in menu:
    print(f"your select item is{item2.capitalize()}")
    total_order += menu[item2]
else:
    print("This item is not available in our shop ")

print(f"Your total amount is {total_order}")

print("Thank You so much for buying items \n Have a nice Day !")