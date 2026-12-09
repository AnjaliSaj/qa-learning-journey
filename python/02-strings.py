#Exercise1 Clean a product name.


product = "  wireless MOUSE "
clean_product = product.strip().title()
print(clean_product)


#EXercise 2:  Make a coupon code uppercase and remove spaces: " save10 " → "SAVE10".

coupon_code =" save10 "
#uppercase_coupon_code = coupon_code.strip().upper()
print(coupon_code.replace(" ", "").upper())
#print(uppercase_coupon_code)

#EXercise 3:  Get the domain from an email address (text after @).

email = "xyz@gmail.com"
domain = email.split('@')[1]
print(domain)

#or

email = "example@yahoo.com"
at_position = email.find("@")
domain = email[at_position+1:]
print(domain)


#Exercise 4:  Check if a SKU starts with "TOY-".

sku = "TOY-1212 BARBIE"
print(sku.startswith("TOY-"))


#Exercise 5.  Mask a card number so only the last 4 digits show: ************1234.

card_number="91919192341234"
masked_number=("*" * (len(card_number)-4)) + card_number[-4:]
print(masked_number)

#EX6.  Count the vowels in a product name.

name= "Television"
lower_name=name.lower()
print(lower_name.count("a")+lower_name.count("e")+lower_name.count("i")
      +lower_name.count("o")+lower_name.count("u"))



#EX7.  Reverse a string with slicing [::-1].

word = "Testing"
print(word[::-1])

#EXercise 8.  Check if a word is a palindrome.

word = "Top spot"
clean=word.lower().replace(" ","")
print(clean==clean[::-1])


#EXercise 9.  Split "red,blue,green" into a list and join it back with " | ".


colors="red,blue,green"
list_colors = colors.split(",")
print(list_colors)
print(" | ".join(list_colors))


#EXercise 10.  Print a receipt line with an f-string: Toy Car x2 ...... $19.98.
product = "Toy Car"
quantity= 2
price = 9.99

total_price= price * quantity
print(f"{product} x{quantity}....${total_price:.2f}")