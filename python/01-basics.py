# Exercise1: Store 3 product prices and print the cart total.

product_1= 11
product_2= 13
product_3= 17

cart_total= product_1+product_2+product_3
print(cart_total)

# Exercise 2: Add 8% sales tax to the total and print it with 2 decimals (round(x, 2))

tax=(8*cart_total)/100
round_value=round(tax,2)
print(tax)
print(round_value)

Total_price= tax+cart_total
print(Total_price)

#Ex 3 Convert a temperature from Celsius to Fahrenheit.

celsius=int(input("Enter celsius="  ))

fahrenheit=((celsius*9)/5)+ 32
print(fahrenheit)

#Ex4 Ask the user for a quantity with input(), convert it with int(), print price × quantity.

price= 10
quantity=int(input("Enter quantity= "))
Total_price= price*quantity
print(Total_price)

#EX 5 Print the type of 19.99, "19.99", 20 and True.

a=19.99
b="19.99"
is_c=True

print(type(a))
print(type(b))
print(type(is_c))

#Ex 6 Split a bill of $87 between 3 people.

total_bill=87
share=total_bill/3

print(share)

#Ex 7 Find how many full boxes of 12 you get from 50 items (//) and how many are left over (%).

no_of_items=50
no_of_box=12

no_of_items_got=no_of_items//no_of_box
print(no_of_items_got)

remaining_items=no_of_items%no_of_box
print(remaining_items)

# Ex 8 Calculate a 15% discount on $64.50.
total_amount= 64.50
discount=15/100*total_amount
print(discount)

discount_amount=total_amount-discount
print(discount_amount)

#Ex 9  Store your name and years of experience and print one sentence using both.

name= input("Enter your name:")
years_of_experience=int(input("Enter your years of experience:"))

print("My name is ",name +" and " +"I have",years_of_experience,"years of experience.")


#Ex 10 Make a deliberate error ("5" + 5), read the message, then fix it.

a=(int("5") + 5) # converted string to integer then added
b=("5" +str(5))  # converted integer tp string then concatenated
print(a)
print(b)
