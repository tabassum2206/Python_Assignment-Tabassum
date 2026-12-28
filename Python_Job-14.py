inventory = {
    "Apple": 10,
    "Mango": 15,
    "Banana": 20,
}

while True:
    print("\n1. Add  2. Show  3. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        fruit = input("Fruit name: ").strip()
        qty = int(input("Quantity: "))
        inventory[fruit] = inventory.get(fruit, 0) + qty
    elif choice == "2":
        for fruit, quantity in inventory.items():
            print(fruit, ":", quantity)
    elif choice == "3":
        break
    else:
        print("Invalid choice")
