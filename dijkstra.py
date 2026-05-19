import sys

# Dijkstra Algorithm Function
def solve(graph, v, start):

    infinite = sys.maxsize

    explored = {node: False for node in graph}

    distance = {node: infinite for node in graph}

    distance[start] = 0

    count = v

    while count:

        currNode = None
        value = infinite

        # Find minimum distance node
        for n in graph:

            if not explored[n] and distance[n] < value:

                currNode = n
                value = distance[n]

        # If no node found
        if currNode is None:
            break

        explored[currNode] = True

        # Update neighbour distances
        for neighbour, weight in graph[currNode]:

            if (not explored[neighbour] and
                distance[currNode] + weight < distance[neighbour]):

                distance[neighbour] = distance[currNode] + weight

        count -= 1

    return distance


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

    # Start node
    start = input("\nEnter starting vertex: ")

    v = len(graph)

    # Call Dijkstra
    result = solve(graph, v, start)

    # Print shortest distances
    print("\nShortest Distance ---->\n")

    for node in result:

        print(f"{start} -> {node} = {result[node]}")


# Run Program
main()