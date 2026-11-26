products = { "A": {"price": 2, "qty": 3}, "B": {"price": 5, "qty": 2} } 
total = 0 
for product in products.values(): 
    total += product["price"] * product["qty"] 
    print(total)






    