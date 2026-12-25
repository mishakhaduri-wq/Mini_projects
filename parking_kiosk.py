print("Parking Payment Kiosk")
cars_served = 0
total_revenue = float(0)
promo_code = "PARK50"  # 50% discount
paid = (1, 2, 5, 10)

while True:
    choice = input("Choose option: 1. Pay parking payment  2. statistics  3. Exit: ")
    if choice == "1":
        while True:
            
            try:
                hours = float(input("How many hours did you use parking?: "))
                if 0 < hours <= 2:
                    cost = hours * 3
                    break
                elif 0 < hours <= 5:
                    cost = 6 + (hours - 2) * 2
                    break
                elif hours > 5:
                    cost = 12 + (hours - 5) * 1
                    break
                else:
                    print("Please enter a correct number")
                    
            except ValueError:
                print("Invalid input! Please enter numbers only")
                
                
        while True:
            has_promo = input("Do you have a promo code? (yes/no): ").strip().lower()
            if has_promo == "yes":
               
                promo = input("Enter your promo code: ").upper().strip()
                if promo == promo_code:
                    cost = cost / 2
                    print(f"Promo code discount! 50%, you should pay {cost} Gel")
                    break
                    
                else:
                    print(f"invalid Promo code, no discount! your payment is {cost} Gel")
                    break
                    

            elif has_promo == "no":
                print(f"No discount available, your payment is {cost} Gel")
                break

            else:
                print("Invalid answer, use yes or no")

        total_pay = 0
        while total_pay < cost:
            try:
                
                payment = int(input("Pay money with 1, 2, 5, 10 banknotes only: "))
                if payment in paid:
                    total_pay += payment
                    if total_pay < cost:
                        print(f"You need to pay {cost - total_pay} Gel more")
                else:
                    print("Incorrect banknotes, use: 1, 2, 5, 10 only")
                    
            except ValueError:
                print("Incorrect value, use numbers only")
        
        if total_pay > cost:
            print(f"Here is your change {total_pay - cost} Gel")

        print("Payment complete")

        cars_served += 1
        total_revenue += cost

    elif choice == "2":
        print(
            f"Statistics:\nServed cars = {cars_served}\nTotal revenue = {total_revenue} Gel"
        )

    elif choice == "3":
        print("System off")
        break
    else:
        print("Incorrect operation")
