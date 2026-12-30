import sys

def dijkstra(graph, src):

    n = len(graph)

    dist = [sys.maxsize] * n
    visited = [False] * n
    parent = [-1] * n

    dist[src] = 0

    for i in range(n):

        minimum = sys.maxsize
        u = -1

        for j in range(n):
            if not visited[j] and dist[j] < minimum:
                minimum = dist[j]
                u = j

        visited[u] = True

        for v in range(n):
            if graph[u][v] and not visited[v]:

                new = dist[u] + graph[u][v]

                if new < dist[v]:
                    dist[v] = new
                    parent[v] = u

    for i in range(n):

        print("Node", chr(65+i), "Distance =", dist[i])

        path = []
        j = i

        while j != -1:
            path.append(chr(65+j))
            j = parent[j]

        path.reverse()

        print("Path:", " -> ".join(path))


graph = [
    [0, 1, 2, 0, 0, 0],
    [1, 0, 0, 5, 1, 0],
    [2, 0, 0, 2, 3, 0],
    [0, 5, 2, 0, 2, 2],
    [0, 1, 3, 2, 0, 1],
    [0, 0, 0, 2, 1, 0]
]

dijkstra(graph, 0)