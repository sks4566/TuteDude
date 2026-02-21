price_dict = {"laptop": 50000, "phone": 20000, "tablet": 15000, "monitor": 10000, "keyboard": 2000, "mouse": 1500, "headphones": 500}
price_dict["smartwatch"] = 8000
print(price_dict)
price_dict["laptop"] = 45000
print(price_dict)

if "phone" in price_dict:
    del price_dict["phone"]
print(price_dict)

avg = 0;
max_price = float('-inf')
min_price = float('inf')
for price in price_dict.values():
    avg += price
    if price > max_price:
        max_price = price
    if price < min_price:
        min_price = price
avg /= len(price_dict)
print(f"Average price: {avg}")
print(f"Maximum price: {max_price}")
print(f"Minimum price: {min_price}")