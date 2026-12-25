print("Cinema Ticket Kiosk")
seats = 20
ticket_price = 15
total_revenue = 0

while True:
    choice = input("Please choose number: 1. Buy ticket  2. Statistics  3. Close: ")

    if choice == "1":
        count = int(input("How many tickets do you want to buy?: "))
        if count > 0 and count <= seats:
            while True:
                is_student = input("Are you a student? yes/no: ").lower().strip()
                if is_student == "yes":
                    price = ticket_price - 3
                    break
                elif is_student == "no":
                    price = ticket_price
                    break
                else:
                    print("Please type yes or no")

            total_cost = price * count
            total_paid = 0
            while total_paid < total_cost:
                paid = int(
                    input(
                        f"Total cost is {total_cost}, Enter payment: 5, 10 or 20 banknotes only: "
                    )
                )
                if paid == 5 or paid == 10 or paid == 20:
                    total_paid += paid

                    if total_paid < total_cost:
                        print(
                            f"Not enough money, you need {total_cost - total_paid} more GEL"
                        )

                else:
                    print("Pay only with 5, 10, 20 banknotes")

            if total_paid > total_cost:
                print(f"Here is your change {total_paid - total_cost}")

            print("Payment complete enjoy movie")
            seats -= count
            total_revenue += total_cost
        else:
            print(f"Sorry, only {seats} seats are available")

    elif choice == "2":
        print(f"Statistics:\nSeats = {seats}\nTotal revenie = {total_revenue}")

    elif choice == "3":
        print("Clossing box office")
        break
    else:
        print("Incorrect, enter only 1, 2, 3 ")
