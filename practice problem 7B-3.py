def member_attendance(event_attendance):
    member={}
    for item in event_attendance:
        name=item[0:(item.index(":"))]
        if name not in member:
            member[name]=1
        else:
            member[name]+=1
    return member

event_attendance = ["Jack : GBM 1", "John : GBM 1", "Jill : GBM 1", "Jack : GBM 2", "John : GBM 2", "Julie : GBM 2", "Jack : GBM 3", "Julie : GBM 3", "Julian : GBM 3", "Jack : Pool Party", "John : Pool Party", "Julie : Pool Party"]
print(member_attendance(event_attendance))