import random
target_number = random.randint(1,10)
input(f"target_number = {target_number}")
guess=int(input("Guess a number between 1 and 10: "))
if guess==target_number:
    print("Congratulations! You guessed the correct number")
elif guess>target_number:
    print("Too high!")
else:
    print("Too low!")