


import heapq


def main(server, tasks):
    available = [(server[i], i) for i in range(len(server))]
    heapq.heapify(available)
    busy = []
    ans = []
    current_time = 0

    for i, duration in enumerate(tasks):
        current_time = max(current_time, i)
        if not available:
            current_time = busy[0][0]

        while busy and busy[0][0]<=current_time:
            busy_time, weight, idx = heapq.heappop(busy)
            heapq.heappush(available, (weight, idx))

        weight, idx = heapq.heappop(available)
        ans.append(idx)
        heapq.heappush(busy, (current_time+duration, weight, idx))
    print(ans)

if __name__ =="__main__":
    main([3,3], [4,4,3,2,1,2])
