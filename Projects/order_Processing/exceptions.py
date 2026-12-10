try:
    product_price = float(input("Enter your price: "))

    if product_price < 0:
        raise ValueError("Price cannot be negative")

except ValueError as error:
    print("Invalid price:", error)

else:
    print("Price entered:", product_price)

finally:
    print("Price validation completed.")