
inventory = {
    "L1": {"name": "Laptop", "available": 2},
    "H1": {"name": "Headset", "available": 3},
    "M1": {"name": "Mouse", "available": 4}
}

# Borrower student ID -> equipment code
active_loans = {}
# Total completed checkouts since startup
successful_loans = 0
while True:
# To do (make menu)
    print("Welcome To IT Equipment Loan Center")
    print("-----------------------------------")
    print("1 - View Inventory and Loan Summary")
    print("2 - Check Out Equipment")
    print("3 - Return Equipment")
    print("4 - Exit")

    menu_selection = input("Please enter a number (1-4):")

    # Error Handling
    # 1) try/except
    # or 2) isdigit() method

    if menu_selection.isdigit():
        menu_selection = int(menu_selection)
        if int(menu_selection) >=1 and int(menu_selection) <=4:
            if menu_selection == 4:
                break
            elif menu_selection == 1:
                print("TO DO: Code for Inventory and loan summary")
            elif menu_selection == 2:
                print("TO DO: Code For Check out equipment")
            elif menu_selection == 3:
                print("TO DO: Code for Return Equipment")