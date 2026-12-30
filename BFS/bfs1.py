from collections import deque
def bfs(graph,start):
    visited=set()
    queue=deque([start])

    while queue:
        node=queue.popleft()
        if node not in visited:
            print(node)
            visited.add(node)

            for neigh in graph[node]:
                if neigh not in visited:
                    queue.append(neigh)

