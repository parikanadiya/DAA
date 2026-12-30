import sys
def min_dist(dist,visited):
    minimum=sys.maxsize
    ind=-1

    for i in range(6):
        if not visited[i] and dist[i] <=minimum:
            minimum=dist[i]
            ind=i
    return ind

def greedy_dijkstra(graph,src):
    dist=[sys.maxsize]*6
    visited=[False]*6

    dist[src]=0
    for i in range(6):
        m=min_dist(dist,visited)
        visited[m]=True

        for k in range(6):
            if(not visited[k] and graph[m][k]
               and dist[m]!=sys.maxsize
               and dist[m]+graph[m][k] < dist[k]):
                print("vertex\tDistance from source")
                for k in range(6):
                    str_val=chr(65+k)
                    print(str_val,"\t",dist[k])


graph=[
    [0,1,2,0,0,0],
    [1,0,0,5,1,0],
    [2,0,0,2,3,0],
    [0,5,2,0,2,2],
    [0,1,3,2,0,1],
    [0,0,0,2,1,0]
]                    
greedy_dijkstra(graph,0)