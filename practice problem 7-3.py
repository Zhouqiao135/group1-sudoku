def remove_four(my_list):
    c=[]
    for item in my_list:
        if item % 10 == 4 or item // 10 == 4:
            c=c+['replaced']
        else:
            c=c+[item]
    print(c)

remove_four([94])