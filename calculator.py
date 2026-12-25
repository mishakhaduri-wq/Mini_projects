print("=" * 5 + "Mini calculator" + "=" * 5 )
while True:
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("operation (+, -, *, /) or q to quit: ").strip().lower()
        match op:
            case "q":
                print("Calculator off")
                break
            case "+":
                print(f"result: {a + b}")
            case "-":
                print(f"result: {a - b}")
            case "*":
                print(f"result: {a * b}")
            case "/":
                print(f"result: {(a / b):.4f}")
            case _:
                print("Incorrect operation")
    except ValueError:
        print("Error: enter numbers only!")
    except ZeroDivisionError:
        print("Error: can't divide by zero!")
