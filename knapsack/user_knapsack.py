def frac_knapsack(cap,val,wt):
    items=[]
    total=0.0
    n=len(val)

    for i in range(n):
        ratio=val[i]//wt[i]
        items.append((ratio,val[i],wt[i]))
    items.sort(reverse=True)

    for ratio,val,wt in items:
        if cap >=wt:
            wt=cap-wt
            total=total+val
        else:
            total=total+(ratio*cap)
            break
    return total

n=int(input("enter number of items : "))
weight=[]
value=[]

for i in range(n):
    wt=int(input("enter weight : "))
    val=int(input("value : "))

    weight.append(wt)
    value.append(val)
capacity=int(input("enter capicity : "))

result=frac_knapsack(capacity,weight,value)
