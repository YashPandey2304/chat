import heapq

# A* Algorithm Function
def a_star(start, goal, graph, heuristic):

    open_list = []

    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}

    parent = {start: None}

    visited = set()

    while open_list:

        f, current = heapq.heappop(open_list)

        print("\nCurrent Node:", current)

        # Goal Found
        if current == goal:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            print("\nFinal Path:", path)

            print("Total Cost:", g_cost[goal])

            return path

        visited.add(current)

        # Explore neighbours
        for neighbour, cost in graph[current]:

            new_g = g_cost[current] + cost

            if neighbour not in g_cost or new_g < g_cost[neighbour]:

                g_cost[neighbour] = new_g

                f_value = new_g + heuristic[neighbour]

                parent[neighbour] = current

                heapq.heappush(open_list, (f_value, neighbour))

    print("No Path Found")


# Main Function
def main():

    graph = {}

    n = int(input("Enter number of nodes: "))

    # Graph Input
    for i in range(n):

        node = input(f"\nEnter node {i+1}: ")

        edges = int(input(f"Enter number of neighbours of {node}: "))

        neighbour_list = []

        for j in range(edges):

            neighbour = input("Enter neighbour node: ")

            cost = int(input("Enter cost: "))

            neighbour_list.append((neighbour, cost))

        graph[node] = neighbour_list

    # Heuristic Input
    heuristic = {}

    print("\nEnter Heuristic Values")

    for node in graph:

        heuristic[node] = int(input(f"Heuristic value for {node}: "))

    # Start and Goal Node
    start = input("\nEnter Start Node: ")

    goal = input("Enter Goal Node: ")

    # Call A* Algorithm
    a_star(start, goal, graph, heuristic)


# Run Program
main()