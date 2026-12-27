print("===== AI PRODUCT ELIGIBILITY CHECKER =====")

product_name = input("Enter product name: ")

budget = float(input("Enter your budget: "))

product_price = float(input("Enter product price: "))

print("\n===== PRODUCT ANALYSIS =====")

print(f"Product: {product_name}")
print(f"Your Budget: {budget}")
print(f"Product Price: {product_price}")

if budget >= product_price:

    remaining = budget - product_price

    print("\nYou can buy this product.")

    print(f"Remaining Budget: {remaining}")

elif budget > 0:

    shortage = product_price - budget

    print("\nYour budget is insufficient.")

    print(f"Additional Amount Required: {shortage}")

else:

    print("\nPlease enter a valid budget.")