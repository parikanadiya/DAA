#activities have start and finish time
def activity_selection(start,finish):

    activities=list(zip(start,finish))

    activities.sort(key=lambda x : x[1])
    # print(activities)
    selected=[]
    last=0

    for start,finish in activities:
        if start >= finish:
            selected.append((start,finish))
            last=finish
    return selected

start=[1,3,0,5,8,5]
finish=[2,4,6,7,9,9]
result=activity_selection(start,finish)
print(result)            