graph=[
    [0,4,3,0,0],
    [4,0,1,2,0],
    [3,1,0,4,0],
    [0,2,4,0,2],
    [0,0,0,2,0]
]
n=5
visited=[False]*n
visited[0]=True

cost=0

for i in range(n-1):
    minimum=999

    for u in range(n):
        if(visited[u]):
            for v in range(n):
                if not visited[v] and graph[u][v] !=0:
                    if graph[u][v] < minimum:
                        minimum=graph[u][v]
                        x=u
                        y=v

    print(x,"-",y,":",minimum)
    visited[y]=True
    cost=cost+minimum

print("total cost: ",cost)                        