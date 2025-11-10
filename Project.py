print("Welcome to Sippin Corner ")
name = input("Enter your name: ")
print(f"Hello, {name}! Let's get you a drink & Cakes.")
total_bill = 0
order_list = []

while True:
    print("\n----Menu----")
    print("1. Drinks")
    print("2. Cakes")
    print("3.Show bill")
    print("4.Payment & Exit")
    choice = input("What would you like to order? (1/2/3): ")

    if choice == "3":
        print("\n=========Invoice=========")
        if len(order_list) == 0:
            print("No items ordered.")
        else:
            print(f"{'Item':20} {'Qty':5} {'Price':8} {'Subtotal'}")
            print("-" * 45)
            for item, qty, price in order_list:
                print(f"{item:20} {qty:<5} ₹{price:<8} ₹{qty * price}")
            print("-" * 45)
            print(f"Total Bill: ₹{total_bill}")

    elif choice == "1":
        print("\n-----Drinks Menu-----")
        print("1. Hot Beverages")
        print("2. Cold Beverages")
        print("3. Juices")
        print("4. Smoothies & Shakes")
        drink = input("What drink would you like to order? ")

        if drink == "1":
            print("\nYou have selected Hot Beverages.")
            print("1. Espresso :- Rs120")
            print("2. Cappuccino :- Rs150")
            print("3. Latte :- Rs180")
            print("4. Hot Chocolate :- Rs200")
            print("5. Tea :- Rs100")
            print("6. Green Tea :- Rs130")
            item = input("In drink what would you like ? ")

            if item == "1":
                qty = int(input("Enter quantity: "))
                order_list.append(("Espresso", qty, 120))
                total_bill += 120 * qty
                print(f"Added {qty} Espresso  - ₹{120 * qty}")
            elif item == "2":
                qty = int(input("Enter quantity: "))
                order_list.append(("Cappuccino", qty, 150))
                total_bill += 150 * qty
                print(f"Added {qty} Cappuccino  - ₹{150 * qty}")
            elif item == "3":
                qty = int(input("Enter quantity: "))
                order_list.append(("Latte", qty, 180))
                total_bill += 180 * qty
                print(f"Added {qty} Latte  - ₹{180 * qty}")
            elif item == "4":
                qty = int(input("Enter quantity: "))
                order_list.append(("Hot Chocolate", qty, 200))
                total_bill += 200 * qty
                print(f"Added {qty} Hot Chocolate  - ₹{200 * qty}")
            elif item == "5":
                qty = int(input("Enter quantity: "))
                order_list.append(("Tea", qty, 100))
                total_bill += 100 * qty
                print(f"Added {qty} Tea  - ₹{100 * qty}")
            elif item == "6":
                qty = int(input("Enter quantity: "))
                order_list.append(("Green Tea", qty, 130))
                total_bill += 130 * qty
                print(f"Added {qty} Green Tea  - ₹{130 * qty}")
            else:
                print("Invalid choice.....")

        elif drink == "2":
            print("\nYou have selected Cold Beverages.")
            print("1. Iced Coffee :- Rs140")
            print("2. Iced Tea :- Rs110")
            print("3. Lemonade :- Rs90")
            print("4. Cold Brew :- Rs160")
            item = input("In drink what would you like ? ")

            if item == "1":
                qty = int(input("Enter quantity: "))
                order_list.append(("Iced Coffee", qty, 140))
                total_bill += 140 * qty
                print(f"Added {qty} Iced Coffee  - ₹{140 * qty}")
            elif item == "2":
                qty = int(input("Enter quantity: "))
                order_list.append(("Iced Tea", qty, 110))
                total_bill += 110 * qty
                print(f"Added {qty} Iced Tea  - ₹{110 * qty}")
            elif item == "3":
                qty = int(input("Enter quantity: "))
                order_list.append(("Lemonade", qty, 90))
                total_bill += 90 * qty
                print(f"Added {qty} Lemonade  - ₹{90 * qty}")
            elif item == "4":
                qty = int(input("Enter quantity: "))
                order_list.append(("Cold Brew", qty, 160))
                total_bill += 160 * qty
                print(f"Added {qty} Cold Brew  - ₹{160 * qty}")
            else:
                print("Invalid choice.....")

        elif drink == "3":
            print("\nYou have selected Juices.")
            print("1. Orange Juice :- Rs80")
            print("2. Apple Juice :- Rs80")
            print("3. Mango Juice :- Rs100")
            print("4. Mixed Fruit Juice :- Rs120")
            item = input("In drink what would you like ? ")

            if item == "1":
                qty = int(input("Enter quantity: "))
                order_list.append(("Orange Juice", qty, 80))
                total_bill += 80 * qty
                print(f"Added {qty} Orange Juice  - ₹{80 * qty}")
            elif item == "2":
                qty = int(input("Enter quantity: "))
                order_list.append(("Apple Juice", qty, 80))
                total_bill += 80 * qty
                print(f"Added {qty} Apple Juice  - ₹{80 * qty}")
            elif item == "3":
                qty = int(input("Enter quantity: "))
                order_list.append(("Mango Juice", qty, 100))
                total_bill += 100 * qty
                print(f"Added {qty} Mango Juice  - ₹{100 * qty}")
            elif item == "4":
                qty = int(input("Enter quantity: "))
                order_list.append(("Mixed Fruit Juice", qty, 120))
                total_bill += 120 * qty
                print(f"Added {qty} Mixed Fruit Juice  - ₹{120 * qty}")
            else:
                print("Invalid choice.....")

        elif drink == "4":
            print("\nYou have selected Smoothies & Shakes.")
            print("1. Strawberry Smoothie :- Rs180")
            print("2. Banana Shake :- Rs150")
            print("3. Chocolate Shake :- Rs200")
            print("4. Mango Smoothie :- Rs180")
            item = input("In drink what would you like ? ")

            if item == "1":
                qty = int(input("Enter quantity: "))
                order_list.append(("Strawberry Smoothie", qty, 180))
                total_bill += 180 * qty
                print(f"Added {qty} Strawberry Smoothie  - ₹{180 * qty}")
            elif item == "2":
                qty = int(input("Enter quantity: "))
                order_list.append(("Banana Shake", qty, 150))
                total_bill += 150 * qty
                print(f"Added {qty} Banana Shake  - ₹{150 * qty}")
            elif item == "3":
                qty = int(input("Enter quantity: "))
                order_list.append(("Chocolate Shake", qty, 200))
                total_bill += 200 * qty
                print(f"Added {qty} Chocolate Shake  - ₹{200 * qty}")
            elif item == "4":
                qty = int(input("Enter quantity: "))
                order_list.append(("Mango Smoothie", qty, 180))
                total_bill += 180 * qty
                print(f"Added {qty} Mango Smoothie  - ₹{180 * qty}")
            else:
                print("Invalid choice.....")
        else:
            print("Invalid drink category.....")

    elif choice == "2":
        print("\nYou have selected Cakes.")
        print("1. Chocolate Cake :- Rs250")
        print("2. Red Velvet Cake :- Rs280")
        print("3. Cheesecake :- Rs300")
        print("4. Black Forest Cake :- Rs260")
        print("5. Cupcake :- Rs100")
        item = input("Which cake would you like? ")

        if item == "1":
            qty = int(input("Enter quantity: "))
            order_list.append(("Chocolate Cake", qty, 250))
            total_bill += 250 * qty
            print(f"Added {qty} Chocolate Cake  - ₹{250 * qty}")
        elif item == "2":
            qty = int(input("Enter quantity: "))
            order_list.append(("Red Velvet Cake", qty, 280))
            total_bill += 280 * qty
            print(f"Added {qty} Red Velvet Cake  - ₹{280 * qty}")
        elif item == "3":
            qty = int(input("Enter quantity: "))
            order_list.append(("Cheesecake", qty, 300))
            total_bill += 300 * qty
            print(f"Added {qty} Cheesecake  - ₹{300 * qty}")
        elif item == "4":
            qty = int(input("Enter quantity: "))
            order_list.append(("Black Forest Cake", qty, 260))
            total_bill += 260 * qty
            print(f"Added {qty} Black Forest Cake  - ₹{260 * qty}")
        elif item == "5":
            qty = int(input("Enter quantity: "))
            order_list.append(("Cupcake", qty, 100))
            total_bill += 100 * qty
            print(f"Added {qty} Cupcake  - ₹{100 * qty}")
        else:
            print("Invalid choice.....")
    elif choice == "4":
        print("Payment Options :")
        print("1.Cash")
        print("2.UPI")
        print("3.Card")
        print("4.Exit")
        print(f"Total Bill: ₹{total_bill}")
        pay= int(input("Please Select Payment Option :"))
        if pay == 1:
            print("Please pay at counter...!")
            print("Thanks For Visting....")
        elif pay ==2:
            upi= str(input("Enter your UPI Id :"))
            if '@' in upi:
                print("Payment successfully Done......!")
                print("Thanks For Visting....")
            else:
                print("Invalid.....!")
        elif pay == 3:
            card= int(input("Enter your Card :"))
            cardpin= str(input("Enter your Card Pin :"))
            if len(cardpin) ==4:
                print("Payment successfully Done......!")
            else:
                print("Invalid.....!")
        elif pay ==4:
            print("Thank you for visiting! 😊")
        break      
    else:
        print("Invalid choice.....")
