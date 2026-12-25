water = 500 #ml
beans = 100 #gr
profit = 0  #Gel

while True:
    choice = input(
        "Choose your coffee: 1. Espresso (3 GEL)  2. Americano (4 GEL)  3. Service menu  4. OFF: "
    )
    if choice == "1":
        if water >= 50 and beans >= 15:
            paid = 0
            while paid < 3:
                try:
                    money = int(input("3 Gel needed Enter coins ( 1 or 2 coins only): "))
                    if money == 1 or money == 2:
                        paid += money
                        if paid < 3:
                            print(
                                f"Your payment is {paid} Gel and you need {3 - paid} more Gel"
                            )

                    else:
                        print("Incorrect money, inly 1 or 2 coins")
                except ValueError:
                    print("Incorrect value! Enter numbers")
            if paid > 3:
                print(f"Your change is {paid - 3}")

            print("enjoy your Espresso coffee")
            water -= 50
            beans -= 15
            profit += 3
        else:
            print("Not enough ingredients")

    elif choice == "2":
        if water >= 150 and beans >= 15:
            paid = 0
            while paid < 4:
                try:
                    money = int(input("4 Gel needed Enter coins ( 1 or 2 coins only): "))
                    if money == 1 or money == 2:
                        paid += money
                        if paid < 4:
                            print(
                                f"Your payment is {paid} Gel and you need {4 - paid} more Gel"
                            )

                    else:
                        print("Incorect coins, use 1 or 2 only")
                except ValueError:
                    print("Incorrect value! Enter numbers")
            if paid > 4:
                print(f"Your change is {paid - 4}")

            print("Enjoy your Americano coffee")
            water -= 150
            beans -= 15
            profit += 4

        else:
            print("Not enough ingredients")

    elif choice == "3":
        print(f"====Service menu:====\nWater = {water}ml\nBeans = {beans}gr\nProfit = {profit} Gel")

    elif choice == "4":
        print("== Machine shutting down, Goodbye. ==")
        break

    else:
        print("Incorrect operation (Enter 1, 2, 3, 4 )")
