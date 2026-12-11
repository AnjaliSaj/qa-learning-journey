# Exercise 1.  Shipping fee: free if the cart is $50 or more, otherwise $5.99.
cart_total = 51
if cart_total>=50:
    print("Free shipping")
else:
    print("Shipping charge: $5.99")


# Exercise 2.  Add $10 if express shipping is chosen.
cart_total = 40
is_express = True

if cart_total>=50:
    shipping=0
    print("Free shipping")
else:
    shipping=5.99
    print("Shipping charge: $5.99")
if is_express:
    shipping+=10
    print("Express charge: $10")

print(f"Cart total- ${cart_total:.2f}, Total Shipping charge- ${shipping:.2f}, Total- ${cart_total+shipping:.2f}")


# Exercise 3.  Discount tier: 5% from $100, 10% from $200, 15% from $500.

price= 1000

if price>=500:
    discount_amount= 15*price/100
    print(f"15% Discount from {price:.2f} : {discount_amount:.2f}")

elif price>=200:
    discount_amount = 10 * price / 100
    print(f"10% Discount from {price:.2f} : {discount_amount:.2f}")

elif price >= 100:
    discount_amount = 5 * price / 100
    print(f"5% Discount from {price:.2f} : {discount_amount:.2f}")
else:
    discount_amount = 0
    print("no discount")

total_amount= price-discount_amount
print(f"Total Amount {total_amount:.2f}")

# Exercise 4.  Login check: print Welcome, Wrong password or Account locked (locked after 3 failed attempts).

is_password_correct =False
failed_attempt=6
if failed_attempt>3:
    print("account locked")
elif  is_password_correct:
    print("Welcome")
else:
    print("Wrong password")



# Exercise 5.  Stock message: In stock, Only X left (under 5), Out of stock (0).

product_quantity = 5

if 0<product_quantity<5 :
    print(f"Only {product_quantity} left")
elif product_quantity>=5:
    print("In stock")
elif product_quantity==0:
    print("Out of stock")
else:
    print("Quantity cannot be less than 0")

# changed order
product_quantity = -2
if product_quantity<0:
    print("Quantity cannot be less than 0")
elif product_quantity==0:
    print("Out of stock")
elif product_quantity<5:
    print(f"Only {product_quantity} left")
else:
    print("In stock")



# Exercise 6.  Leap year check.

year =1000

if (year % 4==0 and  year % 100 !=0) or (year % 400 ==0):
    print("Leap year")
else:
    print("Not leap year")



#Exercise 7. Write a complete Python program that determines and prints the student's grade.

mark = 76
if mark >=90:
    print("A grade")
elif 80<=mark<=89:
    print("B grade")
elif 70<=mark<=79:
    print("C grade")
elif 50<=mark<=69:
    print("Dgrade")
else:
    print("Fail")


#Exercise 8. Write a complete Python program that determines and prints the delivery charge.

purchase_amount = 65

if purchase_amount>=100:
    print("Free Delivery")
elif purchase_amount>=50:
    print("Delivery charge:$5")
elif purchase_amount>=25:
    print("Delivery charge:$10")
else:
    print("Delivery charge:$15")

#Exercise 9. bank approves a loan only when the applicant satisfies both requirements:
#Monthly salary must be at least $3,000.
#Credit score must be at least 700.

salary = 4500
credit_score = 680

if salary>=3000 and credit_score>=700:
    print("Loan approved")
else:
    print("Loan rejected")

#Exercise 10.cinema offers discounted tickets to:
#Children aged 12 or younger.
#Senior citizens aged 60 or older.

age = 65
if age<=12 or age>=60:
    print("Discount available")
else:
    print("Regular ticket price")

#Exercise 11. An employee has not completed mandatory training.
#Write a program using training_completed, if, not and else that displays:
#"Please complete your training" if training is incomplete.
#"Training completed successfully" otherwise.

training_completed =False

if not training_completed:
    print("Please complete your training")
else:
    print("Training completed successfully")


#Exercise 12.An online shopping website allows customers to place an order based on the following requirements:
#The customer must have sufficient wallet balance or a valid credit card.
#The product must be available.
#The customer's account must not be blocked.



wallet = 500
product_price = 800
has_credit_card = True
is_available = True
is_blocked = False

if ((wallet>=product_price or has_credit_card)and is_available and not is_blocked):
    print("Order successful")
else:
    print("Order failed")

#Exercise 13. Write a program that checks whether:
#The number of students is greater than zero.
#Each student can receive at least 5 chocolates.

chocolates = 50
students = 0

if students>0 and (chocolates/students)>=5:
    print("Distribution possible")
else:
    print("Distribution not possible")

#Exercise 14. company provides the following employee benefits:
#Employees aged 60 or older receive retirement benefits.
#Employees with at least 5 years of experience receive a loyalty bonus.
#Permanent employees receive health insurance.

age = 62
experience = 8
is_permanent = True

if age>=60 :
    print("Retirement benefits")
if experience >=5:
    print("Loyalty bonus")
if is_permanent:
    print("Health Insurance")

#Exercise 15. An online shopping website processes an order using the following rules:
# First, check whether the product is available.
# If available, check whether the customer has sufficient money.
# If both requirements are satisfied, display "Order successful".
# If the product is available but the customer has insufficient money, display "Insufficient balance".
# If the product is unavailable, display "Product out of stock".

is_available = True
wallet = 500
product_price = 800

if is_available:
    if wallet>=product_price:
        print("Order succesfull")
    else:
        print("Insufficient")
else:
    print("Product out of stock")



#Exercise 16. A registration form requires the user to enter an email address.
# The user has left the email field empty.
# Write a complete Python program that:
# Creates a variable called email containing an empty string.
# Displays "Email entered" if the email field is non-empty.
# Otherwise, displays "Email is required".


email=""

if not email:
    print("Email is required")
else:
    print("Email entered")

#Exercise 17. A website requires customers to enter their username.
#The website must reject both empty usernames and usernames containing only spaces.

username = "  "

if username.strip():
    print("Username accepted")
else:
    print("Username is required")

#Exercise 18. A company gives employees a bonus based on their performance score.
# Score of 80 or higher: $500 bonus.
# Score below 80: $100 bonus.
# An employee has a performance score of 85.
# Write a complete Python program that stores the appropriate bonus in a variable called bonus and displays it.

score= 85

bonus = 500 if score >=80 else 100

print(bonus)





