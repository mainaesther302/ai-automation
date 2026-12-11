import csv

with open('orders.csv', mode='r', newline='', encoding='utf-8' ) as file:
    reader = csv.DictReader(file)
    total = 0


    for row in reader:
        print(f"Customer: {row['customer']} | Amount: {row['amount']} KES")
        total += float(row['amount'])
    print("Total revenue:", total)

with open( "new_orders.csv", mode='w', newline='', encoding='utf-8') as file:
    fieldnames = ['order_id', 'customer', 'amount', 'currency']
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({'order_id': 12348, 'customer': 'Alice', 'amount': 6000, 'currency': 'KES'})
    writer.writerow({'order_id': 12349, 'customer': 'Bob', 'amount': 4000, 'currency': 'KES'})

with open("new_orders.csv",mode="a", newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writerow({'order_id': 12350, 'customer': 'Charlie', 'amount': 8000, 'currency': 'KES'})

