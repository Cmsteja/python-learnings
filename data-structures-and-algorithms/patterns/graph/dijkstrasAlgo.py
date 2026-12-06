import heapq


def dijkstrasAlgo(graph, source):

    n = len(graph)
    dist = {node: float('inf') for node in graph}
    dist[source] = 0
    min_heap = [(0,source)]
    visited = [False] * n

    while min_heap:
        cost, index = heapq.heappop(min_heap)
        if visited[index]:
            continue
        visited[index] = True

        for neighbour, weight in graph[index]:
            if visited[neighbour]:
                continue
            temp_cost = weight+cost
            if temp_cost<dist[neighbour]:
                dist[neighbour] = temp_cost
                heapq.heappush(min_heap,(temp_cost,neighbour))


    return dist


if __name__ == "__main__":
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [(4, 3)],
        4: []
    }

    start = 0
    shortest_paths = dijkstrasAlgo(graph, start)

    for node, dist in shortest_paths.items():
        print(f"To node {node}: {dist}")