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
    return visited

n=int(input("enter number of vertices : "))
graph={}

for i in range(1,n+1):
    neighbors=list(map(int,input(f"enter neighbor of vertex{i} : " ).split()))
    graph[i]=neighbors

start=1
visited=bfs(graph,start)    

if len(visited)==n:
    print("\nGraph is connected")
else:
    print("\nGraph is not connected")    
