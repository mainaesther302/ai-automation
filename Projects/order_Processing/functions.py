# def welcome_user():
#     print("Welcome to AI Automation!")
#     print("Today I am learning Python functions")
#     print("I am becoming an AI Automation Engineer.")
# welcome_user()


def welcome_user(name):
    print(f"Welcome, {name}!")
    print("You are learning Python functions.")

welcome_user("Esther")
welcome_user("James")
welcome_user("Mary")


def calculate_total(price, quantity):
    result = price * quantity
    return result


def calculate_discount(total_price, discount_percentage):
    discount_amount = total_price * (discount_percentage / 100)
    discounted_price = total_price - discount_amount
    return discount_amount, discounted_price


# Calculate the total order price
total = calculate_total(2000, 3)

# Calculate the discount and final price
discount_amount, final_price = calculate_discount(total, 10)

# Display the results
print("Total price:", total)
print("Discount amount:", discount_amount)
print("Final price:", final_price)


