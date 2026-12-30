from collections import deque

def shortest_path(graph, start, target):

    visited = {start}
    queue = deque([start])

    # Store the previous node of each node
    parent = {}
    parent[start] = None

    while queue:

        node = queue.popleft()

        # If destination is reached
        if node == target:
            break

        # Check all neighboring nodes
        for neighbor in graph[node]:

            if neighbor not in visited:

                visited.add(neighbor)

                # Remember from which node we reached this neighbor
                parent[neighbor] = node

                queue.append(neighbor)

    # If target was not reached
    if target not in parent:
        print("No path exists.")
        return

    # Create the path
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = parent[current]

    # Reverse the path
    path.reverse()

    print("Shortest path:", end=" ")
    print(" -> ".join(map(str, path)))


# Number of vertices
n = int(input("Enter number of vertices: "))

# Create graph
graph = {}

# Take adjacency list input
for i in range(1, n + 1):

    neighbors = list(map(int, input(
        f"Enter neighbors of vertex {i}: "
    ).split()))

    graph[i] = neighbors


# Take starting and destination nodes
start = int(input("Enter starting vertex: "))
target = int(input("Enter destination vertex: "))

# Find shortest path
shortest_path(graph, start, target)