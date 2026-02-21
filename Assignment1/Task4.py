price_dict = {
    "laptop": 50000,
    "phone": 20000,
    "keyboard": 2000,
    "office_chair": 7000,
    "bookshelf": 9000,
    "tshirt": 800,
    "jeans": 2000,
    "novel": 400,
}

products = ["laptop", "phone", "keyboard", "office_chair", "bookshelf", "tshirt", "jeans", "novel"]

category_dict = {
    "laptop": "electronics",
    "phone": "electronics",
    "keyboard": "electronics",
    "office_chair": "furniture",
    "bookshelf": "furniture",
    "tshirt": "clothing",
    "jeans": "clothing",
    "novel": "books",
}

catelog = [(product, price_dict[product], category_dict[product]) for product in products]
print(catelog)

category_to_products = {}
for product_name, price, category in catelog:
    category_to_products.setdefault(category, []).append(product_name)

print(category_to_products)

max_count = max(len(products_list) for products_list in category_to_products.values())
max_categories = [category for category, products_list in category_to_products.items() if len(products_list) == max_count]

for category in max_categories:
    print(f"Products in category with maximum count ({category}): {category_to_products[category]}")

