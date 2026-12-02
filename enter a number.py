#重点复习
numbers = []

number = int(input("Enter a number: "))

while True:
    numbers.append(number)

    if number == 999:
        break

    number = int(input("Enter a number: "))

print("Your input:", end=" ")

for i in range(len(numbers)):
    if i < len(numbers) - 1:
        print(numbers[i], end=", ")
    else:
        print(numbers[i])