
import csv

# 1. Store existing order IDs
order_ids = set()

# 2. Read existing orders
with open('new_orders.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        order_ids.add(row['order_id'])

# 3. Receive a new order
new_order = {
    'order_id': '12351',
    'customer': 'Esther',
    'amount': '9000',
    'currency': 'KES'
}

# 4. Extract the new order ID
order_to_check = new_order['order_id']

# 5. Check for duplicates
if order_to_check in order_ids:
    print(f"Order {order_to_check} already exists.")
else:
    print("New order accepted.")
