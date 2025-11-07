# Function to perform DFS recursively
def dfs(graph, visited, node):
    visited[node] = True
    print(node, end=" ")

    # Visit all connected locations (edges)
    for i in range(len(graph[node])):
        if graph[node][i] == 1 and not visited[i]:
            dfs(graph, visited, i)

# Function to display the adjacency matrix
def display_matrix(graph):
    print("\n🏙️ Adjacency Matrix Representation of City Map:")
    for row in graph:
        print(row)

# Main Program
# Step 1: Input number of locations (nodes)
n = int(input("Enter number of locations in your city: "))

# Step 2: Initialize adjacency matrix
graph = [[0] * n for _ in range(n)]

# Step 3: Input connections between locations
print("\nEnter connections between locations (enter 1 if route exists, else 0):")
for i in range(n):
    for j in range(n):
        if i == j:
            graph[i][j] = 0  # No self-loop
        else:
            graph[i][j] = int(input(f"Is there a route between location {i} and {j}? (1/0): "))

# Step 4: Display adjacency matrix
display_matrix(graph)

# Step 5: Perform DFS traversal
start = int(input("\nEnter starting location for DFS traversal (e.g., 0): "))
visited = [False] * n

print("\n🚗 DFS Traversal Order (Visiting Locations): ", end="")
dfs(graph, visited, start)
print("\n✅ DFS traversal completed.")
