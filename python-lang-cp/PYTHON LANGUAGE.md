
In Python, normal [] is already a list. No list library or import is required.
1. List / Dynamic Array
	a = [10, 20, 30]
	Useful operations:
	a.append(40)          # Add at end: O(1)
	a.pop()               # Remove last: O(1)
	a.pop(1)              # Remove by index: O(n)
	a.insert(1, 15)       # Insert at index: O(n)
	a.remove(20)          # Remove first matching value: O(n)

	a[0]                  # Access: O(1)
	a[-1]                 # Last element
	len(a)
	sum(a)
	min(a)
	max(a)

	20 in a               # Search: O(n)
	a.index(20)           # Find index: O(n), throws error if absent
	a.count(20)
	Sorting:
	a.sort()                      # Changes original list
	a.sort(reverse=True)
	a.sort(key=lambda x: x[1])

	b = sorted(a)                 # Creates new sorted list
	Use a list for arrays, stacks, sorting, and iteration.
2. Stack
	Use a normal list:
	stack = []

	stack.append(10)       # Push
	top = stack[-1]        # Peek
	value = stack.pop()    # Pop
	Avoid removing from the front with pop(0) because it is O(n).
3. Queue / Deque
	from collections import deque

	q = deque()

	q.append(10)           # Add right
	q.appendleft(5)        # Add left
	q.pop()                # Remove right
	q.popleft()            # Remove left
	All these operations are approximately O(1). Use this for BFS and sliding-window problems.
4. Set
	Like maintaining a guest list at an event: quickly check whether someone is already present.
	seen = set()

	seen.add(10)
	seen.remove(10)        # Error if missing
	seen.discard(10)       # Safe if missing
	10 in seen             # O(1) average
	Set operations:
	a | b      # Union
	a & b      # Intersection
	a - b      # Difference
	Use sets for fast membership checking and removing duplicates:
	unique = list(set(numbers))
5. Dictionary / Hash Map
	prices = {}

	prices["apple"] = 100
	prices["apple"]
	prices.get("mango", 0)       # Default if absent
	"apple" in prices
	prices.pop("apple")
	Frequency counting:
	from collections import Counter

	freq = Counter([1, 1, 2, 3])
	print(freq[1])                # 2
	Manual version:
	freq = {}

	counts.items()          # (element, frequency) pairs
	counts.keys()           # Elements
	counts.values()         # Frequencies
	counts.most_common(2)   //This is not found in the dict

	for value in numbers:
	    freq[value] = freq.get(value, 0) + 1
6. Heap / Priority Queue
	Python provides a min-heap:
	import heapq

	heap = []

	heapq.heappush(heap, 10)
	heapq.heappush(heap, 5)

	smallest = heap[0]
	value = heapq.heappop(heap)
	Max-heap using negative numbers:
	heapq.heappush(heap, -value)
	largest = -heapq.heappop(heap)
	Useful for top-K, shortest-path, and scheduling problems.
7. Binary Search
	from bisect import bisect_left, bisect_right

	a = [10, 20, 20, 30]

	index = bisect_left(a, 20)       # First possible position
	right = bisect_right(a, 20)      # Position after last 20
	count = right - index
	The list must already be sorted.
8. Strings
	Strings are immutable:
	s = "competitive"

	s.find("pet")         # Index or -1 if absent
	s.count("t")
	s.startswith("com")
	s.endswith("ive")
	s.split()
	s.replace("com", "Com")
	s[::-1]               # Reverse
	Build large strings efficiently:
	answer = "".join(["a", "b", "c"])
Most Important Toolkit
	Focus on these first:
	1. list using []
	2. dict using {}
	3. set()
	4. collections.deque
	5. collections.Counter
	6. heapq
	7. bisect
	8. sort() and sorted()
	There is no generic find() for lists. Use:
	x in a          # Check existence
	a.index(x)      # Get index
	For competitive coding, always remember the operation’s time complexity. append() is fast, while insert(0, x) and pop(0) are slow.