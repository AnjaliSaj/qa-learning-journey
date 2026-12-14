# Exercise 1.  Make a cart list, add 2 items, remove 1, print the count.
cart = ["Pen","Book","Laptop","keys","Pen","Book"]

cart.append("Shelf")
cart.append("Mouse")
cart.append("pencil")
if "Laptop" in cart:
    cart.remove("Laptop")

print(cart.count("Book"))     # how many times "Book" appears
print(cart.index("Mouse"))    # position of "Mouse" (counting from 0)
cart.insert(0, "Bag")         # add at the start instead of the end
last = cart.pop()             # remove and return the LAST item

print(cart)
print(len(cart))

# Exercise 2.  Sort prices low to high and high to low.
prices = [10,32,28,30.8,20,50,12,30,15,26]

sorted_prices_asc= sorted(prices)
print(sorted_prices_asc)
sorted_prices_desc= sorted(prices, reverse=True)
print(sorted_prices_desc)


# Exercise 3.  Check if "Backpack" is in the cart.
cart = ["Pen","Book","Laptop","keys","Pen","Book","Backpack"]

if "Backpack" in cart:
    print("Product present in cart")
else:
    print("Product not present in cart")

# Exercise 4.  Store orders as [[order_id, total], ...] and print each on a line.
orders = [[101, 24.49], [102, 189.00], [103, 9.99]]

for order_id,total in orders:
    print(f"Order Id : {order_id}, Total: ${total:.2f}")

# Exercise 5.  Get the 3 cheapest prices with sorted() and slicing.

prices = [10, 32, 28, 30.8, 20, 50, 12, 30, 15, 26]

cheapest=sorted(prices)[:2]
print(cheapest)
