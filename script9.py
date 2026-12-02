a=float(input("What is the value of a? "))
b=float(input("What is the value of b? "))
c=float(input("What is the value of c? "))

d=(-b+((b*b-4*a*c)**(1/2)))/(2*a)
e=(-b-((b*b-4*a*c)**(1/2)))/(2*a)

print(f"The solutions for x are {round(d,2)} and {round(e,2)}")