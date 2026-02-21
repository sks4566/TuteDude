products = ["laptop", "phone", "tablet", "monitor", "keyboard"]
sample_product = ("laptop", 50000, "electronics")

print(products[1])
print(products[-1]) 

products.append("mouse")
products.append("headphones")
print(products)

sample_product_list = list(sample_product)
print(sample_product_list)
sample_product_list[1] = 45000
sample_product = tuple(sample_product_list)
print(sample_product)