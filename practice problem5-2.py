value=float(input("What is the current monetary value? "))
current=input("What is the current currency ")
desired=input("What is the desired currency ")

def usd_cad(value):
    usd=value/1.24
    return usd
def cad_usd(value):
    cad=1.24*value
    return cad
def usd_yen(value):
    usd=value/108.59
    return usd
def yen_usd(value):
    yen=value*108.59
    return yen
def cad_yen(value):
    cad=(124*value)/10859
    return cad
def yen_cad(value):
    yen=(10859*value)/124
    return yen

if current==desired:
    print(value)
elif current=="YEN" and desired=="CAD":
    print(round(cad_yen(value),2))
elif current=="USD" and desired=="YEN":
    print(round(yen_usd(value),2))