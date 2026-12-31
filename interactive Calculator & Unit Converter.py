# PROJECT 01
# Interactive Calculator & Unit Converter
 def calculator():
    print("\n--- BASIC CALCULATOR ---")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except ValueError:
            print("Invalid input! Enter a number.")

    while True:
        try:
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input! Enter a number.")

    operator = input("Enter operation (+, -, *, /): ")

    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid operator!")


def km_to_miles():
    km = float(input("Enter distance in kilometres: "))
    miles = km * 0.621371
    print("Distance in miles:", miles)


def celsius_to_fahrenheit():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)


def currency_converter():
    amount = float(input("Enter amount: "))
    rate = float(input("Enter exchange rate (target currency per 1 source currency): "))
    print("Converted amount:", amount * rate)


# Main program

while True:
    print("\n===== INTERACTIVE CALCULATOR =====")
    print("1. Basic Calculator")
    print("2. Kilometres to Miles")
    print("3. Celsius to Fahrenheit")
    print("4. Currency Converter")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    try:
        if choice == "1":
            calculator()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            currency_converter()
        elif choice == "5":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice! Please select 1 to 5.")

    except ValueError:
        print("Invalid input! Please enter numeric values.")