products = ["laptop", "phone", "tablet", "monitor", "keyboard"]
sample_product = ("laptop", 50000, "electronics")
product_categories = {"electronics", "furniture", "clothing", "toys", "books"}

product_categories.add("electronics")
print(product_categories)

# check if category exists in the set
category_to_check = "furniture"
if category_to_check in product_categories:
    print(True)

print("Total number of categories:", len(product_categories))