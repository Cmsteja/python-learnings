import heapq

# This is useful to find the
# minimum spanning tree

def primsAlgorithm(points):
    n = len(points)
    min_heap = [(0,0)]
    edges_count = 0
    visited = [False]*n
    tot_cost = 0
    while edges_count<n:
        cost, index = heapq.heappop(min_heap)
        if visited[index]:
            continue
        edges_count+=1
        tot_cost +=cost
        visited[index]=True
        for i in range(n):
            if not visited[i]:
                dist = abs(points[i][0]-points[index][0])+abs(points[i][1]-points[index][1])
                heapq.heappush(min_heap, (dist,i))
    return tot_cost
if __name__ == '__main__':
    print("hi")
    print(primsAlgorithm([[0,0],[2,2],[3,10],[5,2],[7,0]]))