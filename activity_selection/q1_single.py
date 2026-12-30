def activity_selection(activities):

    activities.sort(key=lambda x : x[2])

    selected=[]
    selected.append(activities[0])
    last_finish=activities[0][2]

    for i in range(1,len(activities)):
        start=activities[i][1]
        finish=activities[i][2]

        if start >= last_finish:
            selected.append(activities[i])
            last_finish=finish

    print("selected activities : ")
    for activity in selected:
        print("activity:",activity[0],
              "start:",activity[1],
              "end:",activity[2])

    print("maximum number of activities : ",len(selected))

n=int(input("enter number of activities"))
activities=[]

for i in range(n):
    name=input("enter name : ")
    start=int(input("enter start time :"))
    end=int(input("enter end time : "))

    activities.append((name,start,end))
activity_selection(activities)    

    