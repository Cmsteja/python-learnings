import heapq

from sortedcontainers import SortedList
def main(k, arrival, load):
    available = SortedList(range(k))
    count = [0]*k
    busy = []
    for idx, (request_time, request_load) in enumerate(zip(arrival, load)):
        while busy and busy[0][0]<=request_time:
            duration, server_id = heapq.heappop(busy)
            available.add(server_id)
        if not available:
            continue
        target = idx%k
        server_id = available.bisect_left(target)
        if server_id<len(available):
            chosen = available.pop(server_id)
        else:
            chosen = available.pop(0)

        count[chosen]+=1
        heapq.heappush(busy,(request_time+request_load,chosen))

    maxi = max(count)
    print( [i  for i, iteration in enumerate(count) if iteration==maxi])
if __name__ == '__main__':
    main(3, [1,2,3,4,5], [5,2,3,3,3])
    main(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3])