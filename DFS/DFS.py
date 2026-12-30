def dfs(graph,start,visited=None):
    if visited is None:
        visited=set()
    print(start,end="")
    visited.add(start)

    for neigh in graph[start]:
        if neigh not in visited:
            dfs(graph,neigh,visited)

graph={
  'A':['B','C'],
  'B':['A','D','E'],
  'C':['A'],
  'D':['B'],
  'E':['B']
}
dfs(graph,'A')

#A B D E C