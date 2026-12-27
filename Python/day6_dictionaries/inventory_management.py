inventory = {
    "Laptop": {"price": 50000, "stock": 5},
    "Mouse": {"price": 500, "stock": 20},
    "Keyboard": {"price": 1500, "stock": 10}
}

while True:
    print("\n--- INVENTORY MANAGEMENT SYSTEM ---")
    print("1. Add product")
    print("2. Update stock")
    print("3. Sell product")
    print("4. Search product")
    print("5. Display all products")
    print("6. Total inventory value")
    print("7. Highest inventory value")
    print("8. Exit")

    operation = input("Enter your choice: ").strip()

    # 1. Add product
    if operation == "1":
        product = input("Enter product name: ").strip().title()

        if product in inventory:
            print("Product already exists!")
        elif not product:
            print("Product name cannot be empty!")
        else:
            try:
                price = int(input("Enter price: "))
                stock = int(input("Enter stock: "))

                if price <= 0 or stock < 0:
                    print("Invalid price or stock!")
                else:
                    inventory[product] = {
                        "price": price,
                        "stock": stock
                    }
                    print("Product added successfully!")

            except ValueError:
                print("Please enter valid integers.")

    # 2. Update stock
    elif operation == "2":
        product = input("Enter product name: ").strip().title()

        if product not in inventory:
            print("Product not found!")
        else:
            try:
                stock = int(input("Enter new stock quantity: "))

                if stock < 0:
                    print("Stock cannot be negative!")
                else:
                    inventory[product]["stock"] = stock
                    print("Stock updated successfully!")

            except ValueError:
                print("Please enter a valid integer.")

    # 3. Sell product
    elif operation == "3":
        product = input("Enter product name: ").strip().title()

        if product not in inventory:
            print("Product not found!")
        else:
            try:
                quantity = int(input("Enter quantity to sell: "))

                if quantity <= 0:
                    print("Enter a positive quantity!")

                elif quantity > inventory[product]["stock"]:
                    print("Insufficient stock!")

                else:
                    inventory[product]["stock"] -= quantity
                    print("Product sold successfully!")
                    print("Remaining stock:", inventory[product]["stock"])

            except ValueError:
                print("Please enter a valid integer.")

    # 4. Search product
    elif operation == "4":
        product = input("Enter product name: ").strip().title()

        if product in inventory:
            print("Product:", product)
            print("Price:", inventory[product]["price"])
            print("Stock:", inventory[product]["stock"])
        else:
            print("Product not found!")

    # 5. Display all products
    elif operation == "5":
        if not inventory:
            print("Inventory is empty!")
        else:
            for product, details in inventory.items():
                print(f"\nProduct: {product}")
                print(f"Price: {details['price']}")
                print(f"Stock: {details['stock']}")

    # 6. Total inventory value
    elif operation == "6":
        total = 0

        for product, details in inventory.items():
            total += details["price"] * details["stock"]

        print(f"Total inventory value: Rs. {total:,}")

    # 7. Highest inventory value
    elif operation == "7":
        if not inventory:
            print("Inventory is empty!")
        else:
            values = {}

            for product, details in inventory.items():
                values[product] = details["price"] * details["stock"]

            highest = max(values, key=values.get)

            print("Highest value product:", highest)
            print(f"Inventory value: Rs. {values[highest]:,}")

    # 8. Exit
    elif operation == "8":
        print("Exiting inventory management system.")
        break

    else:
        print("Invalid choice! Please select from 1 to 8.")
