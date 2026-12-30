# Exercise 1.  A product as a dict (name, price, stock); print each key and value.

product = {"name": "Laptop", "price": 1500, "stock": 10}
for key, value in product.items():
    print(f"{key} -> {value}")

# Exercise 2.  Increase stock by 5; delete a key; use .get() for a key that does not exist.
product["stock"] += 5
removed_value = product.pop("price")
print(product.get("price", "Not exist"))  # not set
print(product.get("colour"))  # None
# print(product["colour"])                    #KeyError: 'colour'
print("Removed price :", removed_value)
print(product)

# Exercise 3.  Count how often each word appears in a sentence.
sentence = "Python is easy. Python is fun! Learning Python is useful, and learning is important. !!!"
word_frequency={}

for word in sentence.lower().split():
    clean_word=word.strip(",.?!")
    if clean_word:
        word_frequency[clean_word]=word_frequency.get(clean_word,0)+1
print("Final frequency dictionary: ",word_frequency)

for word,frequency in word_frequency.items():
    print(f"{word}->{frequency}")


# Exercise 4.  Group a list of orders by customer: {"Ana": [101, 103], "Ravi": [102]}.







# Exercise 5.  Find the unique cities in a list of customers with a set.
cities = ["Newyork", "Seattle", "Texas", "Newyork", "Texas", "Chicago", "Seattle"]
unique_cities = set(cities)

print("Cities", cities)
print("Unique cities:", (unique_cities))

# Exercise 6.  Cart as {product: quantity}; calculate the total with a price dict.

cart = {"Toy car": 3, "bottel":3,"Barbie": 2, "Bat": 1, "Ball": 4, "pencil": 5}
price = {"Barbie": 100, "Toy car": 250, "Bat": 50, "Ball": 40}

total_value = 0
for product, quantity in cart.items():
    if product not in price:
        print(f"Product {product} has no price")
    else:
        line_total = quantity * price[product]
        total_value += line_total
        print(f"{product} -> {line_total}")
print("Total value", total_value)


