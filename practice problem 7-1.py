def program(my_list):
    a=sum(my_list)
    print(f"Average Temperature: {round(a/7,2)}")
    b=max(my_list)
    print(f"Highest Temperature: {b}")
    c=min(my_list)
    print(f"Lowest Temperature: {c}")
    if round(a/7,2)<=15:
        print("Suggested Activity: It's quite cold. Consider indoor activities.")
    elif round(a/7,2)<=25 and round(a/7,2)>15:
        print("Suggested Activity: Perfect weather for outdoor activities like hiking.")
    else:
        print("Suggested Activity: It's warm. A good time for swimming or beach visits.")

program([20, 22, 18, 21, 19, 23, 20])