temperature=int(input("What’s the current temperature in Celsius? "))
weather=input("What is the current weather condition (sunny, rainy, snowy)? ")
if weather=="sunny":
    if temperature>=25:
        print("It’s a great day for the beach!")
    elif 15<=temperature<25:
        print("Perfect weather for a picnic.")
    else:
        print("It’s a sunny day, but it’s chilly. How about a brisk walk?")
elif weather=="rainy":
    if temperature>=20:
        print("Grab an umbrella and go on a peaceful rain walk.")
    else:
        print("Stay in, make some tea, and watch a movie.")
else:
    print("Time to build a snowman!")