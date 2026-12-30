def dijkstra(g,start):
    n=len(g)
    dist=[9999]*n
    visited=[False]*n
    dist[start]=0

    for i in range(n):
        min=999
        u=-1

        for j in range(n):
            if visited[j]==False and dist[j] < min:
                min=dist[j]
                u=j
        visited[u]=True

        for v in range(n):
            if g[u][v]!=0 and visited[v]==False:
                new=dist[u] +  g[u][v]       

                if new < dist[v]:
                  dist[v]=new
    print("shortest distance")
    for i in range(n):
        print (start,"to",i,"=",dist[i])              

g=[
    [ 0,2,4,0],
    [2,0,1,5],
    [4,1,0,0],
    [0,5,0,0]
]
dijkstra(g,0)