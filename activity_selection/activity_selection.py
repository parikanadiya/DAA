def activity(start,finish):
    activities=list(zip(start,finish))
    activities.sort(key=lambda x:x[1])

    selected=[]
    last=0

    for s,f in activities:
        if s>=last:
            selected.append((s,f))
            last=f
    return selected

start=[1,3,0,5,8,5]
finish=[2,4,6,7,9,9]    
result=activity(start,finish)
print(result)    