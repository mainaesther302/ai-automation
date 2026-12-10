class InvalidQuantityError(Exception):
    pass

try:
    order_quantity = int(input("Enter order quantity"))
    if order_quantity <= 0:
        raise InvalidQuantityError("Quantity must be greater than zero")
except InvalidQuantityError:
    print("Quantity must be greater than zero")
except ValueError as error:
    print("Enter a valid quantity", error)
else:
    print("Quantity entered:", order_quantity)
finally:
    print("Order validation completed")
   

