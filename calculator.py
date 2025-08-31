def calculator():
    print("Welcome to the Py Calculator 🧮")
    print("This calculator perform addition (+), subtraction (-), multiplication (*), and division (/) on any numbers.")
    print("Type 'exit' anytime to quit.\n")

    while True:
        try:
            # Get first number from user input
            num1 = input("Enter the first number: ")
            if num1.lower() == 'exit':
                break
            num1 = float(num1)

            # Get the second number
            num2 = input("Enter the second number: ")
            if num2.lower() == 'exit':
                break
            num2 = float(num2)

            #Capture the operation
            operation = input("Enter the operation (+, -, *, /): ")
            if operation.lower() == 'exit':
                break

            # Perform operation
            if operation == '+':
                result = num1 + num2
                print(f"✅ {num1} + {num2} = {result}\n")
            elif operation == '-':
                result = num1 - num2
                print(f"✅ {num1} - {num2} = {result}\n")
            elif operation == '*':
                result = num1 * num2
                print(f"✅ {num1} * {num2} = {result}\n")
            elif operation == '/':
                if num2 == 0:
                    print("❌ Error: Division by zero is not allowed.\n")
                else:
                    result = num1 / num2
                    print(f"✅ {num1} / {num2} = {result}\n")
            else:
                print("⚠ Invalid operation. Please use +, -, *, or /.\n")

        except ValueError:
            print("⚠ Invalid input! Please enter a valid number.\n")

    print("👋 Thanks for using the Py calculator! Goodbye.")


# Run the calculator
calculator()