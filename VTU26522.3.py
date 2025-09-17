import networkx as nx

# Create a graph
G = nx.grid_2d_graph(5, 5)  # A 5x5 grid graph

# Define start and goal nodes
start = (0, 0)
goal = (4, 4)

# Define heuristic function: here, Manhattan distance on the grid
def heuristic(a, b):
    (x1, y1) = a
    (x2, y2) = b
    return abs(x1 - x2) + abs(y1 - y2)

# Find path using A*
path = nx.astar_path(G, start, goal, heuristic=heuristic)

print("Path found:", path)
