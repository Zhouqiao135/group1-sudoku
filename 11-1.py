def divide_numbers(numbers):
    for i in range(len(numbers)):
        try:
            divisor = float(input("Enter a divisor: "))
            numbers[i] /= divisor

        except EOFError:
            print("ValueError")
        except ZeroDivisionError:
            print("ZeroDivisionError")
        except ValueError:
            print("ValueError")
        break
    return numbers