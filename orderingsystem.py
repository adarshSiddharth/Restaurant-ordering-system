menu = {
    'Pizza': 100,
    'Pasta': 90,
    'Burger': 50,
    'Salad': 80,
    'Coffee': 40,
}

print("=== Welcome to Jon's Restaurant ===")
print("Menu:")
for item, price in menu.items():
    print(f"{item:10} : {price} Rs")

order = {}
while True:
    item = input("\nEnter the item you want to order: ").title()
    if item in menu:
        qty = int(input(f"Enter quantity of {item}: "))
        order[item] = order.get(item, 0) + qty
        print(f"{qty} x {item} added to your order.")
    else:
        print("❌ Sorry, item not available.")

    another = input("Do you want to add another item? (yes/no): ").lower()
    if another != 'yes':
        break

# Bill Calculation
print("\n=== Your Bill Receipt ===")
total = 0
for item, qty in order.items():
    price = menu[item] * qty
    total += price
    print(f"{item:10} x{qty} = {price} Rs")

print(f"\nTotal Bill: {total} Rs")
