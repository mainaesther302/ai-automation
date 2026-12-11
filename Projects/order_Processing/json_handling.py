import json

order ={
    "order_id": 12345,
    "customer": "Esther",
    "amount": 5000,
    "currency": "KES"
}

# serialize the order dictionary to a JSON string
order_json = json.dumps(order, indent=4)
print("Order JSON:\n", order_json)

#  deserialize the JSON string back to a Python dictionary
order_data = json.loads(order_json)
print("Order Dictionary:\n", order_data)
print(type(order_data))
print(order_data["customer"])

with open("order.json", "w") as f:
    json.dump(order, f, indent=4)

# saving data to a JSON file
with open("order.json", "r") as f:
    saved_order = json.load(f)
    print("Order from file:\n", saved_order)
    print(type(saved_order))
    print(saved_order["amount"])

orders=[ {
        "order_id": 12345,
        "customer": "Esther",
        "amount": 5000,
        "currency": "KES"
    },
    {
        "order_id": 12346,
        "customer": "John",
        "amount": 3000,
        "currency": "KES"
    },
    {
        "order_id": 12347,
        "customer": "Mary",
        "amount": 7500,
        "currency": "KES"
    }]

with open("orders.json", "w") as f:
    json.dump(orders, f, indent=4)

with open("orders.json", "r") as f:
    saved_orders = json.load(f)
    for order in saved_orders:
         print(
        f"Customer: {order['customer']} | "
        f"Amount: {order['currency']} {order['amount']}"
    )

# sum of all order amounts
total = 0

for order in saved_orders:
    total += order["amount"]

print("Total revenue:", total)

# number of orders
num_orders = len(saved_orders)
print("Number of orders:", num_orders)

# average order value
average_order_value = total / num_orders
if num_orders > 0:
    average_order_value = total / num_orders
else:
    average_order_value = 0
print("Average order value:", average_order_value)

# highest-value order and customer name
highest_order = max(saved_orders, key=lambda x: x["amount"])
print("Highest-value order:", highest_order)
highest_customer = highest_order["customer"]
print("Customer with highest-value order:", highest_customer)
        
    
    
    


