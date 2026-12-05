try:
    number = int(input("Enter a number: "))
    errnum = 20/number
except ValueError:
    print("Invalid input. Please enter a valid integer.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
else:
    print(f"You entered the number: {number}")
    print(f"Result of 20 divided by {number} is: {errnum}")
finally:
    print("Execution completed.")