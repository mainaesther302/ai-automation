
with open ("orders.txt", "a") as f:
    f.write("Order 001 - Esther - KSh 5,000\n")
with open("orders.txt", "a") as f:
    f.write("Order 002 - John - KSh 3,000\n") 
with open("orders.txt", "a") as f:
    f.write("Order 003 - Mary - KSh 7,500\n")




# with open("orders.txt", "r") as f:
#     print(f.read())  
with open("orders.txt", "r") as f:
    orders = f.readlines()

print(orders)
print(len(orders))

