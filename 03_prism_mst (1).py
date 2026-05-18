from heapq import heappush, heappop

# Prim's Algorithm Function
def solve(graph, start):

    isMST = {node: False for node in graph}

    parent = {node: None for node in graph}

    priority_queue = []

    heappush(priority_queue, (0, start, None))

    cost = 0

    mst_edges = []

    while priority_queue:

        wt, node, par = heappop(priority_queue)

        if isMST[node]:
            continue

        isMST[node] = True

        cost += wt

        parent[node] = par

        if par is not None:
            mst_edges.append((wt, node, par))

        for neighbour, weight in graph[node]:

            if not isMST[neighbour]:
                heappush(priority_queue, (weight, neighbour, node))

    print("\nMST Cost =", cost)

    return mst_edges


# Main Function
def main():

    graph = {}

    n = int(input("Enter number of vertices: "))

    # Taking graph input
    for i in range(n):

        node = input(f"\nEnter vertex {i+1}: ")

        edges = int(input(f"Enter number of neighbours of {node}: "))

        neighbour_list = []

        for j in range(edges):

            neighbour = input("Enter neighbour: ")

            weight = int(input("Enter weight: "))

            neighbour_list.append((neighbour, weight))

        graph[node] = neighbour_list

    # Starting node
    start = input("\nEnter starting vertex: ")

    # Call Prim's Algorithm
    result = solve(graph, start)

    print("\nEdges in MST:")

    for wt, node, par in result:
        print(f"{par} -> {node} : {wt}")


# Run Program
main()