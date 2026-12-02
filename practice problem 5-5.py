weight=float(input("Your weight (kg): "))
height=float(input("Your height (m): "))
def BMI(weight,height):
    answer=weight/(height**2)
    return answer
a=BMI(weight,height)
print("Your BMI is",round(a,2))
if a<18.5:
    print("You are in the underweight category")
elif 18.5<=a<24.9:
    print("You are in the normal weight category")
elif 24.9<=a<29.9:
    print("You are in the overweight category")
else:
    print("You are in the obese category")