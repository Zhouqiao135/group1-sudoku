def find_mountains(my_list,a):
    c=[]
    for item in my_list:
        if item >= a:
            c=c+[item]
    print(c)
    return c

find_mountains([25, 50, 10, 12, 23, 7, 27], 23)