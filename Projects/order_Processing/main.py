
import logging

from functions import welcome_user, calculate_total, calculate_discount

logging.basicConfig(
    filename="order_processing.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    customer_name = input("Enter customer name: ")
    welcome_user(customer_name)

    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    if price <= 0:
        raise ValueError("Price must be greater than zero")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    total = calculate_total(price, quantity)

    print("Order total:", total)

    discount_percentage = float(
        input("Enter discount percentage: ")
    )

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount_amount, final_price = calculate_discount(
        total, discount_percentage
    )

    print("\n----- ORDER SUMMARY -----")
    print("Customer:", customer_name)
    print("Order total:", total)
    print("Discount:", discount_amount)
    print("Final price:", final_price)

    logging.info(
        "Order completed for %s. Final price: %s",
        customer_name,
        final_price
    )

except ValueError as error:
    logging.error("Order processing failed: %s", error)
    print("Order processing error:", error)