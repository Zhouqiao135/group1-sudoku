def member_attendance(event_attendance):
   # creates a list to store the organization's members
   members = {}


   # iterates through each sign-in in the list
   for sign_in in event_attendance:
       # slices the sign-in to isolate the member name
       name = sign_in[0:sign_in.index(":") - 1]
       # if the member is not in the map yet, add them to the map
       if name not in members.keys():
           members[name] = 1
       # if the member is already in the map, increment their event count
       else:
           members[name] += 1


   # return the map of members
   return members

print(member_attendance(["Jack : GBM 1", "John : GBM 1", "Jill : GBM 1", "Jack : GBM 2", "John : GBM 2", "Julie : GBM 2"]))