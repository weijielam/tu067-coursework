# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 01
# - Question: 1, 2, 3
#
# Q1. Add validation when adding stock:
#   i. if the stock ID already exists just add to it's quantity 
#   ii. else create new stock item
# Q2. Add a sale menu
# Q3. Add validation to the sale menu

menu_option = 0
stock = []

while menu_option != 4:
    try:
        print("\t***********************")
        print("\t*       Menu          *")
        print("\t***********************")
        print("\t* 1) Add Stock        *")
        print("\t* 2) Stock List       *")
        print("\t* 3) Sell stock       *")
        print("\t***********************")
        print("\t* 4) Exit             *")
        print("\t***********************")
        
        menu_option = int(input("\tPlease enter menu option: "))

        if menu_option == 1:
            print("\t***********************")
            print("\t*   Add Stock         *")
            print("\t***********************")

            stock_id = input("\tPlease enter stock ID: ")
            description = input("\tPlease enter stock description: ")
            sale_price = float(input("\tPlease enter sale price: "))
            quantity = int(input("\tPlease enter quantity: "))

            # Check if stock_id is already in stock array
            # If stock_id already exists, add quantity to the existing entry
            already_added = False
            for entry in stock:
                if entry[0] == stock_id:
                    entry[3] += quantity
                    already_added = True
                    print(f"\tStock already exists, added {quantity} to quantity")
                    break
            
            # If stock_id doesn't exist just append stock entry to existing list
            if already_added == False:
                new_stock_item = [stock_id, description, sale_price, quantity]
                stock.append(new_stock_item)

        elif menu_option == 2:
            print("\t***********************")
            print("\t*   Stock  List       *")
            print("\t***********************")
            print("\t------------------------------------------------------------------------")
            print("\t{0:<15}".format("Stock ID") + "{0:<15}".format("Description") + "{0:<15}".format("Price") + "{0:<15}".format("Quantity"))
            print("\t------------------------------------------------------------------------")

            for stock_item in stock:
                print("\t", end="")
                for detail in stock_item:
                    print("{0:<15}".format(detail), end="")
                print()

        # Method for sale menu
        elif menu_option == 3:
            print("\t***********************")
            print("\t*   Sell Stock        *")
            print("\t***********************")

            # Enter in stock and quantity to sell
            stock_id = input("\tPlease enter stock ID: ")
            quantity = int(input("\tPlease enter quantity: "))
            exists = False 

            # Handle cases where quantity amount is invalid
            if quantity < 0:
                print(f"\tInvalid input. Quantity {quantity} is less than zero.")
            
            else:
                # Check if stock_id is already in stock array        
                # If stock_id already exists, subtract quantity from the existing entry
                for entry in stock:
                    if entry[0] == stock_id:
                        exists = True
                        # If quantity of stock sold does not equal a negative number, proceed with selling
                        if (entry[3] - quantity) >= 0:
                            entry[3] -= quantity
                            print(f"\tSubtracted {quantity} from stock {stock_id}")
                            break
                        # Else if 
                        elif (entry[3] - quantity) < 0: 
                            print(f"\tCannot sell {quantity}. Current quantity is: {entry[3]}")
                            break
                
                # If stock_id doesn't exist just append stock entry to existing list
                if exists == False:
                    print(f"\tNo stock with id {stock_id} exists in Stock List.")


        # Exit program
        elif menu_option == 4:
            pass
        else:
            print("Error - Please enter number between 1 and 4.")
    # Catch errors for quantity input not being a valid number.
    except ValueError:
        print("Error: Input must be a number")