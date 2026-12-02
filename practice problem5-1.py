word=input("What format do you want to convert to? ")
temperature=float(input("What is your temperature? "))
def celsius_to_fahrenheit(temperature):
    fahrenheit = temperature * 1.8 + 32
    return fahrenheit

def fahrenheit_to_celsius(temperature):
    celsius = (temperature-32)*5/9
    return celsius

if word == "fahrenheit":
    print(f"{temperature} celsius is",round(celsius_to_fahrenheit(temperature),2), "in fahrenheit")
else:
    print(f"{temperature} fahrenheit is {round(fahrenheit_to_celsius(temperature),2)}  in celsius")