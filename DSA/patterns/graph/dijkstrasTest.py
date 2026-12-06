import heapq


def main(graph, source):
    dist = {node: float("inf") for node in graph}
    dist[source]=0
    min_heap = [(0,source)]
    visited = [False]*len(graph)
    while min_heap:
        cost, node = heapq.heappop(min_heap)
        if visited[node]:
            continue
        visited[node] = True
        for index, costi in graph[node]:
            if not visited[index]:
                if dist[index]> cost+costi:
                    dist[index] = cost+costi
                    heapq.heappush(min_heap, ((cost+costi),index))
    return dist
if __name__ =="__main__":
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [(4, 3)],
        4: []
    }

    start = 0
    print(main(graph, start))