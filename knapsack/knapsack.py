def knapsack_algo(capicity,weight,values):
    items=[]
    n=len(values)

    total=0.0

    for i in range(n):
        ratio=values[i]/weight[i]
        items.append((ratio,values[i],weight[i]))
    items.sort(reverse=True)
    for ratio,value,wt in items:
        if capicity>=wt:
            capicity=capicity-wt
            total=total+value
        else:
            total=total+(ratio*capicity)
            break
    return total

weight=[20,10,30]
values=[100,60,120]
capicity=50
result=knapsack_algo(capicity,weight,values)

print("maximum total value : ",result)