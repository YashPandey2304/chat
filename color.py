n = int(input("Enter number of vertices: "))

# Input graph as adjacency matrix
graph = []

print("\nEnter adjacency matrix:")

for i in range(n):

    row = list(map(int, input().split()))

    graph.append(row)

# Number of colors
m = int(input("\nEnter number of colors: "))

# Color array
color = [0] * n


# Check if color is safe
def is_safe(node, c):

    for k in range(n):

        # Adjacent node has same color
        if graph[node][k] == 1 and color[k] == c:
            return False

    return True


# Backtracking function
def solve(node):

    # All nodes colored
    if node == n:

        print("\nSolution Found")
        print("Color Assignment:", color)

        return True

    # Try all colors
    for c in range(1, m + 1):

        if is_safe(node, c):

            color[node] = c

            # Recur for next node
            if solve(node + 1):
                return True

            # Backtrack
            color[node] = 0

    return False


# Start solving
if not solve(0):

    print("No Solution")