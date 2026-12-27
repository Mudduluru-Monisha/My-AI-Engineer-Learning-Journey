inventory = {
    "Laptop": {"price": 50000, "stock": 5},
    "Mouse": {"price": 500, "stock": 20},
    "Keyboard": {"price": 1500, "stock": 10}
}

operation = input("Enter the operation: ").lower().strip()

if operation == 'add':
    product = input("Enter the product name: ")
    inventory[product] = {'price': int(input("Enter the price of product: ")), 'stock': int(input("Enter how much stock you have: "))}
    print(inventory[product])

elif operation == 'update':
    product = input("enter the name of product you want to update: ")
    inventory.update({product: {'price': int(input("enter the price: ")), 'stock': int(input('Enter how much stock you have now: '))}})
    print(inventory.get(product))

elif operation == 'sell':
    product = input("Enter the product which you want to sell: ")
    if inventory.get(product,{}).get("stock") == 0:
        print("No stock available")
    else:
        inventory[product]['stock'] -= 1
        print(f'Sold {product}. Current stock: {inventory[product]["stock"]}')

elif operation == 'search':
    product = input("Enter the product which you want to search: ")
    print(f'{inventory[product]}')

elif operation == 'display':
    print(inventory.keys())

elif operation == 'total':
    total = 0
    for product,details in inventory.items():
        total += (inventory[product]['price'] * inventory[product]['stock'])

    print(f'total inventory value: {total}')

elif operation == 'highest inventory value':
    values = {}
    for product,details in inventory.items():
        values[product] = inventory[product]["stock"] * inventory[product]['price']

    print(max(values, key = values.get))

else:
    print("Enter a valid operation")