
import logging

# Configure logging
logging.basicConfig(
    filename="order_processing.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def welcome_user(name):
    print(f"Welcome, {name}!")
    print("You are learning Python functions.")

    logging.info("Customer welcomed: %s", name)


def calculate_total(price, quantity):

    # Validate inputs
    if price <= 0:
        raise ValueError("Price must be greater than zero")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    logging.info("Starting order total calculation")

    result = price * quantity

    logging.info("Order total calculated: %s", result)

    return result


def calculate_discount(total_price, discount_percentage):

    # Validate inputs
    if total_price < 0:
        raise ValueError("Total price cannot be negative")

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100")

    logging.info("Calculating discount")

    discount_amount = total_price * (discount_percentage / 100)
    discounted_price = total_price - discount_amount

    logging.info(
        "Discount applied: %s. Final price: %s",
        discount_amount,
        discounted_price
    )

    return discount_amount, discounted_price


# Main execution
if __name__ == "__main__":

    welcome_user("Esther")

    # Calculate the total order price
    total = calculate_total(2000, 3)

    # Calculate the discount and final price
    discount_amount, final_price = calculate_discount(total, 10)

    # Display results
    print("Total price:", total)
    print("Discount amount:", discount_amount)
    print("Final price:", final_price)
