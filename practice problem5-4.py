PV=float(input("Initial savings amount: $"))
r=float(input("Annual interest rate: "))
n=float(input("Number of years for savings: "))
def FV(PV,r,n):
    Estimated=((1+r/100)**n)*PV
    return Estimated
a=round(FV(PV,r,n),2)
print(f"Estimated future value: ${a}")