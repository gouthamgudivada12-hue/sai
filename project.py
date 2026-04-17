# Hi-CAS Inventory & Intelligent Consumption System

# Global data
inventory = {}
consumption = {}

# Add item
def add_item():
    name = input("Enter Item Name: ")
    qty = int(input("Enter Quantity: "))
    threshold = int(input("Enter Minimum Threshold: "))

    inventory[name] = {
        "quantity": qty,
        "threshold": threshold
    }

    consumption[name] = 0

    print("Item added successfully!\n")


# Auto order function (NEW)
def place_order(name):
    print(f"📦 ORDER PLACED: {name} is out of stock!")
    print("Supplier notified for restocking.\n")


# Use item
def use_item():
    name = input("Enter Item Name used: ")

    if name in inventory:
        qty = int(input("Enter quantity used: "))

        if qty <= inventory[name]["quantity"]:
            inventory[name]["quantity"] -= qty
            consumption[name] += qty

            print("Stock updated automatically!")

            # Low stock alert
            if inventory[name]["quantity"] < inventory[name]["threshold"]:
                print("⚠ ALERT: Low stock for", name)
            # OUT OF STOCK → AUTO ORDER
            if inventory[name]["quantity"] == 0:
                place_order(name)

        else:
            print("Not enough stock!\n")
    else:
        print("Item not found!\n")


# View inventory
def view_inventory():
    print("\n--- Current Inventory ---")

    if not inventory:
        print("Inventory is empty\n")
    else:
        for item, details in inventory.items():
            print(f"{item} | Qty: {details['quantity']} | Threshold: {details['threshold']}")
    print()


# Analytics
def analytics():
    print("\n--- Consumption Analytics ---")

    if not consumption:
        print("No data available\n")
    else:
        for item, used in consumption.items():
            print(f"{item} | Total Used: {used}")
    print()


# Main menu
while True:
    print("=== Hi-CAS Smart Inventory System ===")
    print("1. Add Item")
    print("2. Use Item (Maintenance)")
    print("3. View Inventory")
    print("4. Consumption Analytics")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        use_item()
    elif choice == "3":
        view_inventory()
    elif choice == "4":
        analytics()
    elif choice == "5":
        print("Exiting system...")
        break
    else:
        print("Invalid choice\n")
