
# Graph representation

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}


# Breadth First Search (BFS)

def BFS(graph, start):

    visited = set()
    queue = [start]

    visited.add(start)

    while queue:

        node = queue.pop(0)
        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)
                queue.append(neighbour)


# Depth First Search (DFS)

def DFS(graph, node, visited=None):

    if visited is None:
        visited = set()

    visited.add(node)
    print(node, end=" ")

    for neighbour in graph[node]:
  
        if neighbour not in visited:

            DFS(graph, neighbour, visited)


# Display results

print("BFS Traversal:")
BFS(graph, 'A')

print("\nDFS Traversal:")
DFS(graph, 'A')
