print("--------------------------------'Dinner Corner'--------------------------------------")
print("Press 1 for order fast food")
print("Press 2 for order drinks")
print("Press 3 for order desi food")
print("Press 4 for order Western food")

choice = int(input("Enter Choice : "))

# -------------------- MAIN MENU --------------------
if choice == 1:
    print("Fast food")
    print("1--Burger")
    print("2--Pizza")
    print("3--Pasta")
    choice = int(input("Enter Choice for fast food :"))

    # ------------------ BURGER ------------------
    if choice == 1:
        print("Burger")
        print("1--Chicken Burger")
        print("2--Beef Burger")
        print("3--Lamb Burger")
        choice = int(input("Enter Choice for portion : "))

        # Chicken / Beef / Lamb Burger
        if choice == 1 or choice == 2 or choice == 3:
            print("1--Alone order")
            print("2--Family order")
            choice = int(input("Enter Choice for order : "))
            if choice == 1 or choice == 2:
                print("order placed,Anything Else?")
            else:
                print("Invalid input")
        else:
            print("Invalid input")

    # ------------------ PIZZA ------------------
    elif choice == 2:
        print("1--Chicken Pizza")
        print("2--Beef Pizza")
        print("3--Lamb Pizza")
        choice = int(input("Enter Choice for portion : "))

        if choice in [1, 2, 3]:
            print("1--Large")
            print("2--Small")
            print("3--Medium")
            choice = int(input("Enter Choice for order : "))
            if choice in [1, 2, 3]:
                print("order placed,Anything Else?")
            else:
                print("Invalid input")
        else:
            print("Invalid input")

    # ------------------ PASTA ------------------
    elif choice == 3:
        print("1--Chicken Pasta")
        print("2--Beef Pasta")
        print("3--Lamb Pasta")
        choice = int(input("Enter Choice for type : "))

        if choice in [1, 2, 3]:
            print("1--Alone order")
            print("2--Family order")
            order = int(input("Enter Choice for order : "))
            if order in [1, 2]:
                print("order placed,Anything Else?")
            else:
                print("Invalid input")
        else:
            print("Invalid input")

    else:
        print("Invalid input")

# -------------------- DRINKS MENU --------------------
elif choice == 2:
    print("Drinks")
    print("1--Tea")
    print("2--Coffee")

    drink = int(input("Enter Choice for Drinks : "))
    print("1--Hot")
    print("2--Cold")
    temp = int(input("Enter Choice for order : "))

    if temp in [1, 2]:
        print("order placed,Anything Else?")
    else:
        print("Invalid input")

# -------------------- DESI FOOD --------------------
elif choice == 3:
    print("Desi Food")
    print("1--kabab")
    print("2--Karai")
    print("3--Tikka")
    choice = int(input("Enter Choice for desi food : "))

    # ---------------- KABAB ----------------
    if choice == 1:
        print("1--Seekh Kabab")
        print("2--Reshmi Kabab")
        kabab = int(input("Enter Choice for order : "))

        if kabab in [1, 2]:
            print("1--Half")
            print("2--Full")
            portion = int(input("Enter Choice for order : "))

            if portion in [1, 2]:
                print("1--Family Order")
                print("2--Alone Order")
                order = int(input("Enter Choice for order : "))
                if order in [1, 2]:
                    print("order placed,Anything Else?")
                else:
                    print("Invalid input")
            else:
                print("Invalid input")
        else:
            print("Invalid input")

    # ---------------- KARAHI ----------------
    elif choice == 2:
        print("1--CHICKEN KARAHI")
        print("2--CHICKEN WHITE KARAHI")
        print("3--PANEER KARHAI")
        karahi = int(input("Enter Choice for Karahi : "))

        if karahi == 1:
            print("1--Half")
            print("2--Full")
            portion = int(input("Enter Choice for order : "))
            if portion == 1:
                print("1--Family Order")
                print("2--Alone Order")
                o = int(input("Enter Choice for order : "))
                if o in [1, 2]:
                    print("order placed,Anything Else?")
                else:
                    print("Invalid input")
        elif karahi in [2, 3]:
            print("1--Family Order")
            print("2--Alone Order")
            o = int(input("Enter choice for Order : "))
            if o in [1, 2]:
                print("order placed,Anything Else?")
            else:
                print("Invalid input")

    # ---------------- TIKKA ----------------
    elif choice == 3:
        print("1--Chicken tikka")
        print("2--Beef tikka")
        print("3--Lamb tikka")
        tikka = int(input("Enter Choice for Chicken tikka : "))

        if tikka in [1, 2, 3]:
            print("1--Half Plate")
            print("2--Full Plate")
            plate = int(input("Enter Choice for order : "))

            if plate in [1, 2]:
                print("1--Alone Deal")
                print("2--Family Deal")
                deal = int(input("Enter Choice for order : "))
                if deal in [1, 2]:
                    print("order placed,Anything Else?")
                else:
                    print("Invalid input")
        else:
            print("Invalid input")
    else:
        print("Invalid input")

# -------------------- WESTERN FOOD --------------------
elif choice == 4:
    print("-----Western Food------")
    print("1--Hamburger")
    print("2--Steak")
    print("3--Fajita")
    choice = int(input("Enter Choice for Western food : "))

    if choice in [1, 2, 3]:
        print("1--Alone Deal")
        print("2--Family Deal")
        deal = int(input("Enter Choice for order : "))
        if deal in [1, 2]:
            print("order placed,Anything Else?")
        else:
            print("Invalid input")
    else:
        print("Invalid input")

else:
    print("Invalid input")
