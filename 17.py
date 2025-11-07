# Function to perform BFS on a graph
def bfs(graph, start):
    visited = []          # List to keep track of visited nodes
    queue = []            # Initialize a queue for BFS
    
    queue.append(start)
    visited.append(start)

    print("\n🚗 BFS Traversal Order (Visiting Locations):", end=" ")

    while queue:
        current = queue.pop(0)
        print(current, end=" ")

        # Traverse all adjacent (connected) locations
        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

# Function to display the adjacency list
def display_graph(graph):
    print("\n📍 Adjacency List Representation of City Map:")
    for node in graph:
        print(f"Location {node}: {graph[node]}")

# Main Program
graph = {}

# Step 1: Input number of locations (nodes)
n = int(input("Enter the number of locations in your city: "))

# Step 2: Create adjacency list
for i in range(n):
    connections = input(f"Enter connected locations for {i} (space-separated): ")
    if connections.strip():
        graph[i] = list(map(int, connections.split()))
    else:
        graph[i] = []

# Step 3: Display adjacency list
display_graph(graph)

# Step 4: Start BFS from location 0 (can be changed)
start_location = int(input("\nEnter starting location for BFS traversal (e.g., 0): "))
bfs(graph, start_location)
print("\n✅ BFS traversal completed.")
