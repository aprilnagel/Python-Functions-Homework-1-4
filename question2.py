print('======== SIMPLE CALCULATOR ========')

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

def calculaor():
    while True:
        print("Select operation (1-4):")
        print('1. Addition (+)')
        print('2. Subtraction (-)')
        print('3. Multiplication (*)')      
        print('4. Division (/)')
        print("5. Exit")
        
        operation = input("Option:")
        
        if operation == "1":
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif operation == "2":
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif operation == "3":
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif operation == "4":
            if num2 != 0:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
            else:
                print("Error: Division by zero is not allowed.Exit the calculator and try again.")
        elif operation == "5":
            print("Exiting the calculator. Goodbye!")
            break
        else:
            print("Invalid operation selected.")

calculaor()