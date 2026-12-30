def fr(c,v,w):
    total=0.0
    n=len(v)
    items=[]

    for i in range(n):
        ratio=v[i]//w[i]
        items.append((ratio,v,w))
    items.sort(reverse=True)

    for ratio,v,w in items:
        if w <= c:
            c=c-w
            total=total+v
        else:
            total=total + (ratio*w)
            break
    return total      
n=int(input("enter num of items"))
wi=[]
va=[]

for i in range(n):
    w=int(input("enter weight: "))
    v=int(input("enter value: "))
    wi.append(w)
    va.append(v)
c=int(input("enter capacity: "))
result=fr(c,wi,va)    