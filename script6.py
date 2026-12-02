import math

result = 0.0
calculation_sum = 0.0
calculation_count = 0

print(f"Current Result: {result}")

while True:
    print()
    print("Calculator Menu")
    print("---------------")
    print("0. Exit Program")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Logarithm")
    print("7. Display Average")
    print()

    selection = int(input("Enter Menu Selection: "))

    if selection == 0:
        print("Thanks for using this calculator. Goodbye!")
        break

    elif selection == 7:
        if calculation_count == 0:
            print("Error: No calculations yet to average!")
        else:
            average = calculation_sum / calculation_count
            print(f"Sum of calculations: {calculation_sum}")
            print(f"Number of calculations: {calculation_count}")
            print(f"Average of calculations: {average:.2f}")

        # Do NOT print the menu here.
        continue

    elif selection < 1 or selection > 6:
        print("Error: Invalid selection!")
        continue

    # Options 1-6
    first = input("Enter first operand: ")
    second = input("Enter second operand: ")

    if first == "RESULT":
        operand1 = result
    else:
        operand1 = float(first)

    if second == "RESULT":
        operand2 = result
    else:
        operand2 = float(second)

    if selection == 1:
        result = operand1 + operand2

    elif selection == 2:
        result = operand1 - operand2

    elif selection == 3:
        result = operand1 * operand2

    elif selection == 4:
        result = operand1 / operand2

    elif selection == 5:
        result = operand1 ** operand2

    elif selection == 6:
        result = math.log(operand2, operand1)

    calculation_sum += result
    calculation_count += 1

    print(f"Current Result: {result}")