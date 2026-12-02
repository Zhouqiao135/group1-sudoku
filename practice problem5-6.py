def roll(dice1, dice2):
    a=dice1
    b=dice2
    if a<=b:
        for i in range(1,dice1+1):
            for j in range(i,dice2+1):
                print("(",i,",",j,")", end=" ")
            print()
    else:
        for i in range(1,dice2+1):
            for j in range(i,dice1+1):
                print("(",i,",",j,")", end=" ")
            print()
roll(4,6)
