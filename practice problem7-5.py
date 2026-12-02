def higher_course_level(courses1, courses2):
    p1=0
    p2=0
    c1=0
    c2=0
    for item1 in courses1:
        a1=int(item1[3:7])
        c1=c1+a1
        p1=p1+1
    for item2 in courses2:
        a2=int(item2[3:7])
        c2=c2+a2
        p2=p2+1
    average1=c1/p1
    average2=c2/p2
    if average1>average2:
        print(1)
    elif average1<average2:
        print(2)
    else:
        print(0)

higher_course_level(["COP3502C", "MAC2313", "CDA3101", "EEL4712C"], ["MAC2311", "COP3504C", "IDS2935", "COT3100", "EEL3701C"])