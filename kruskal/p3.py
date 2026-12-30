def kru(n,edges):
    parent=list(range(n))

    def find(x):
        if parent[x]!=x:
            parent[x]=find(parent[x])
        return parent[x]

    edges.sort()
    mst=[]
    cost=0

    for w,u,v in edges:
        a=find(u)
        b=find(v)

        if a!=b:
            parent[b]=a
            mst.append((u,v,w))
            cost=cost+w

        if len(mst)==n-1:
            break
        
    return mst,cost

edges=[
        (4,0,1),
        (3,0,2),
        (1,1,2),
        (2,1,3),
        (4,2,3),
        (2,3,4)
]  
mst,cost=kru(5,edges)
print("MST: ",mst)
print("cost: ",cost)          