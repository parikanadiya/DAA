from collections import deque

def shortest_path(graph, start, destinition):

    visited = {start}
    queue = deque([start])

    # Store the previous node of each node
    parent = {}
    parent[start] = None

    while queue:

        city = queue.popleft()

        # If destination is reached
        if city == destinition:
            break

        # Check all neighboring nodes
        for neighbor in graph[city]:

            if neighbor not in visited:

                visited.add(neighbor)

                # Remember from which node we reached this neighbor
                parent[neighbor] = city

                queue.append(neighbor)

    # If target was not reached
    if destinition not in parent:
        print("No path exists.")
        return

    # Create the path
    path = []
    current = destinition

    while current is not None:
        path.append(current)
        current = parent[current]

    # Reverse the path
    path.reverse()

    print("Shortest path:", end=" ")
    print(" -> ".join( path))


# Number of vertices
n = int(input("Enter number of cities: "))

# Create graph
graph = {}

# Take adjacency list input
for i in range(n):
    city=input(f"Enter name of city {i+1}: ")
    neighbors = input(f"Enter neighbors of city {city} (space-separated): ").split()    
    graph[city] = neighbors


# Take starting and destination nodes
start = int(input("Enter starting vertex: "))
destinition = int(input("Enter destination vertex: "))

# Find shortest path
shortest_path(graph, start, destinition)