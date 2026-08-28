cart = float(input("Enter cart amount: ₹"))

membership = input("Are you a premium member? (yes/no): ").lower()
coupon = input("Enter coupon code: ").upper()
festival = input("Is festival sale active? (yes/no): ").lower()

discount = 0

# Cart discount
if cart >= 5000:
    discount = 20

elif cart >= 2500:
    discount = 10

elif cart >= 1000:
    discount = 5

else:
    discount = 0


# Premium membership
if membership == "yes":
    discount += 5


# Coupon
if coupon == "SAVE10":
    discount += 10

elif coupon == "SAVE5":
    discount += 5

elif coupon == "":
    pass

else:
    print("⚠️ Invalid coupon code")


# Festival sale
if festival == "yes":
    discount += 5


# Maximum discount
if discount > 30:
    discount = 30


discount_amount = cart * discount / 100
final_price = cart - discount_amount


print("\n====== ORDER SUMMARY ======")
print("Cart Amount   : ₹", cart)
print("Discount      :", discount, "%")
print("Discount Value : ₹", discount_amount)
print("Final Price   : ₹", final_price)
