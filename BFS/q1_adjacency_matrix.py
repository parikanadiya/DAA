#adjacency matrix
from collections import deque

def bfs(graph,start,n):
    visited=set()
    queue=deque([start])

    print("BFS traversal : ",end="")

    while queue:
        node=queue.popleft()

        if node not in visited:
            print(node,end="")
            visited.add(node)

            for neighbor in range(n):
                if graph[node][neighbor]==1 and neighbor not in visited:
                    queue.append(neighbor)

n=int(input("enter number of vertices : "))
graph=[]

print("enter adjacency matrix: ")
for i in range(n):
    row=list(map(int,input().split()))  #input gets "0 1 1 0 0"-->split()-["0","1","1","0","0"]-->list[0,1,1,0,0]
    graph.append(row)

start=int(input("enter starting vertex : "))
bfs(graph,start,n)    

