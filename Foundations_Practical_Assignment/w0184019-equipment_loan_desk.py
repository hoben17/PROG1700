
inventory = {
    "L1": {"name": "Laptop", "available": 2},
    "H1": {"name": "Headset", "available": 3},
    "M1": {"name": "Mouse", "available": 4}
}

# Borrower student ID -> equipment code
active_loans = {
    "S101": "L1",
    "S102": "H1",
}

# Counter
# Total completed checkouts since startup of the program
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
                def view_loans():
                
                #print("TO DO: Code for Inventory and loan summary")
                # def view_loans():
                #print("ID  Equipment Available")
                #for key, value in inventory.items():
                 #   name, availabe = value.values()
                  #  print("key, name, available")
                #for key, value in active_loans.items():
                 #   print(key)                


            elif menu_selection == 2:
                #print()
                #TO DO:
                # ask for student id
                # check for value input (no spaces, no )
                # use regular expressions(***FUTURE***)
                user_id = input("Enter your user ID:")
                if len(user_id) == 4 and user_id[0].isalpha() and user_id[1:].isdigit():
                    print("Valid ID format")
                else:
                    print("Invalid ID format")
                

            elif menu_selection == 3:
                print("TO DO: Code for Return Equipment")
        else:
            print("Invalid selection. Please enter 1, 2, 3, 4")
    else:
        print("Invalid selection. Please enter valid number")