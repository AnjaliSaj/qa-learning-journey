# Exercise 1.  Sum a list of cart prices with a loop (not sum()).
cart_price = [10, 20, 30]
cart_total = 0
for price in cart_price:
    cart_total += price

print(cart_total)
print(sum(cart_price))  # to check

# Exercise 2.  Find the most expensive item with a loop.

cart_price = [10, 20, 30]
highest_price = cart_price[0]

for price in cart_price:
    if price > highest_price:
        highest_price = price
print(f"Expensive: {highest_price}")

# Exercise 3.  Count items over $20.
cart=[12,20,11,12,76,40,30]

item_over_price =0

for price in cart:
    if price>20:
        item_over_price+=1
print(f"item_over_price in cart: {item_over_price}")

# Exercise 4.  Simulate login: a while loop that allows 3 attempts, then prints Locked.

correct_password="Hello123"
attempt=0

while attempt<3:
    password= input("Enter your password: ")
    if password==correct_password:
        print("Successfully logged in")
        break

    else:
        attempt += 1
        print("Incorrect password")
if attempt==3:
    print("Account locked")

# Exercise 5.  Print order numbers ORD-001 to ORD-010 with range().
for order_number in range(1,11):
    print(f"ORD-{order_number:03d}")

# Exercise 6.  Stop at the first out-of-stock item (break).
product_quantity=[2,3,5,0,2,4,0,5]

for stock in product_quantity:
    if stock==0:
        print("Product out of stock")
        break

    print(f"Product stock-{stock}")

##Alternate way

stock_levels = [2, 3, 5, 0, 2, 4, 0, 5]

for position, quantity in enumerate(stock_levels, start=1):
    if quantity == 0:
        print(f"Item {position} is out of stock - stopping")
        break
    print(f"Item {position}: {quantity} in stock")



# Exercise 7.  Skip free gift items when totalling (continue).

item_price =[200,150,100,50,200]
total_price=0
cart_total=sum(item_price)

for price in item_price:
    if price<=50 and cart_total>500:
        continue
    total_price+=price
print(f"Total: {total_price}")
