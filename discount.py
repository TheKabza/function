
def calculate_discount(price, discount_percentage):
    print(f"Calculating discount for price: {price} with discount percentage: {discount_percentage}")
    if price < 0 or discount_percentage < 0:
        return "Price and discount percentage should be non-negative."
    if discount_percentage >= 20:
        final_price = price * (1 - discount_percentage / 100)
        return final_price
    else:
        return "No discount applicable."

print(calculate_discount(100, 30))

price = float(input("Enter the price of the item: "))
discount_percentage = float(input("Enter the discount percentage: "))
print(calculate_discount(price, discount_percentage))