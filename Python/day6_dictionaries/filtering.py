    # Create a new dictionary containing only products whose prices are greater than or equal to ₹500.

products = {
    "Pen": 20,
    "Bag": 800,
    "Notebook": 100,
    "Shoes": 1500,
    "Watch": 500
}

new_products = {}

for product,price in products.items():
    if price>=500:
        new_products[product] = price

print(new_products)