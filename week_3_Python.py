#Question number one

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

print(calculate_discount(100, 25))  # 25% discount = 75.0
print(calculate_discount(200, 10))  # Less than 20% = 200
print(calculate_discount(500, 50))  # 50% discount = 250.0


#Question number two

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
price = float(input("Enter the original price of the item: "))

discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)

print(f"The final price after discount is: {final_price}")
