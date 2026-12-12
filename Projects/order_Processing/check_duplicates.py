
import csv
import os


def check_duplicate(order_id, filename):
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row['order_id'].strip() == str(order_id).strip():
                    return True

            return False

    except FileNotFoundError:
        return False


def save_order(order, filename):
    fieldnames = ['order_id', 'customer', 'amount', 'currency']

    # Create the directory if necessary
    directory = os.path.dirname(filename)
    if directory:
        os.makedirs(directory, exist_ok=True)

    # Reject duplicate orders
    if check_duplicate(order['order_id'], filename):
        print(f"Order {order['order_id']} already exists. Rejected.")
        return False

    # Check whether the file exists and is empty
    file_exists = os.path.exists(filename)
    file_is_empty = not file_exists or os.path.getsize(filename) == 0

    # Append the order
    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file_is_empty:
            writer.writeheader()

        writer.writerow(order)

    print(f"Order {order['order_id']} saved successfully.")
    return True


# Test the implementation
order1 = {
    'order_id': '12351',
    'customer': 'Esther',
    'amount': '9000',
    'currency': 'KES'
}

order2 = {
    'order_id': '12352',
    'customer': 'James',
    'amount': '4500',
    'currency': 'KES'
}

order3 = {
    'order_id': '12351',
    'customer': 'Esther',
    'amount': '9000',
    'currency': 'KES'
}

save_order(order1, 'new_orders.csv')
save_order(order2, 'new_orders.csv')
save_order(order3, 'new_orders.csv')
