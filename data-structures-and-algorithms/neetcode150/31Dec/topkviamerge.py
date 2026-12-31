import heapq
from collections import Counter


def top_k_via_merge(lists: list[list[int]], k: int) -> list[int]:
    if k <= 0 or not lists:
        return []

    # Min-heap entries: (value, list_idx, elem_idx)
    heap: list[tuple[int, int, int]] = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    print(heap)

    counts: Counter[int] = Counter()
    while heap:
        val, i, j = heapq.heappop(heap)
        counts[val] += 1
        print(counts)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))

    # Min-heap of (count, value) to keep top k
    top_heap: list[tuple[int, int]] = []
    for val, count in counts.items():
        if len(top_heap) < k:
            heapq.heappush(top_heap, (count, val))
        elif count > top_heap[0][0]:
            heapq.heapreplace(top_heap, (count, val))

    top_heap.sort(key=lambda x: (-x[0], x[1]))
    return [val for _, val in top_heap]

if __name__ == '__main__':
    print(top_k_via_merge([[1,2],[3,4],[3,5]], 3))