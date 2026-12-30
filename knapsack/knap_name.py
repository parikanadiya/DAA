def knapsack(capicity,items):
    n=len(items)
    new=[]
    total=0.0

    for i in range(n):
        name=items[i][0]
        value=items[i][1]
        weight=items[i][2]

        ratio=value/weight

        new.append((ratio,name,value,weight))
    new.sort(reverse=True)

    for ratio,name,value,weight in new:
        if capicity >= weight:
            weight=weight-capicity
            total=total+value     
        else:
            total=total+(ratio * capicity)
            break
    return total    
         






n=int(input("enter no of items"))
items=[]

for i in range(n):
    name=input("enter name : ")
    value=int(input("enter value : "))
    weight=int(input("enter wight : "))
    items.append((name,value,weight))

capicity=int(input("enter capicity : "))
result=knapsack(capicity,items)
print(result)

