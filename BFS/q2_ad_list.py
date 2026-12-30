#adjajency list
from collections import deque

def bfs(graph,start):
    visited=set()
    queue=deque([start])

    print("BFS traversal : ",end="")

    while queue:
        node=queue.popleft()

        if node not in visited:
            print(node,end="")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

n=int(input("enter number of vertices : "))
graph={}

for i in range(1,n+1):
    neighbors=list(map(int,input(f"enter neighbor of vertex{i} : " ).split()))
    graph[i]=neighbors

start=int(input("enter starting vertex : "))
bfs(graph,start)    

# enter number of vertices : 5
# enter neighbor of vertex1 : 2 3
# enter neighbor of vertex2 : 1 4 5
# enter neighbor of vertex3 : 1
# enter neighbor of vertex4 : 2
# enter neighbor of vertex5 : 2
# enter starting vertex : 1
# BFS traversal : 12345

# graph={
#     1:[2,3],
#     2:[1,4,5],
#     3:[1],
#     4:[2],
#     5:[2]
# }