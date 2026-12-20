# Python language — collections quick reference

Python already has lists, dictionaries, and sets built in. Import only the specialised tools below.

## Choose the right tool

| Need                             | Tool      | Key cost                             |
| -------------------------------- | --------- | ------------------------------------ |
| Indexed sequence or stack        | `list`    | Index O(1); append amortised O(1)    |
| Queue / operations at both ends  | `deque`   | Append/pop at either end O(1)        |
| Membership / deduplication       | `set`     | Lookup average O(1)                  |
| Key → value lookup               | `dict`    | Lookup average O(1)                  |
| Frequency counts                 | `Counter` | Counting n values: O(n) average      |
| Repeated smallest-item retrieval | `heapq`   | Peek O(1); push/pop O(log n)         |
| Search a sorted sequence         | `bisect`  | Search O(log n); list insertion O(n) |

## Lists and stacks

```python
values = [10, 20, 30]
values.append(40)
last = values.pop()  # 40
values.insert(1, 15)  # [10, 15, 20, 30]
values.remove(20)  # Removes the first match
position = values.index(30)  # 2
sorted_copy = sorted(values, reverse=True)

stack = [10, 20]
top = stack[-1]  # Peek: 20
popped = stack.pop()  # 20
```

`sort()` changes the list and returns `None`; `sorted()` creates a new list. Sorting is O(n log n) worst case. `pop(0)`, insertion/removal in the middle, membership, and `index()` are O(n). Empty-stack access raises `IndexError`; a missing value in `remove()`/`index()` raises `ValueError`.

For pairs, use `sorted(pairs, key=lambda pair: pair[1])` to sort by the second element.

## Queues — use deque

```python
from collections import deque

queue = deque([10, 20])
queue.append(30)
first = queue.popleft()  # 10
queue.appendleft(5)  # deque([5, 20, 30])
```

Useful for BFS and sliding windows. Avoid a list's `pop(0)` for queues. Removing from an empty deque raises `IndexError`; middle indexing is O(n).

## Sets — membership and deduplication

Like an event guest list: quickly check whether someone is already present.

```python
seen = {10, 20}
seen.add(30)
seen.discard(99)  # No error if absent
other = {20, 40}
shared = seen & other  # {20}
combined = seen | other  # {10, 20, 30, 40}
only_seen = seen - other  # {10, 30}
```

`set()` creates an empty set; `{}` creates an empty dictionary. Sets have no guaranteed iteration order. `remove()` raises `KeyError` if absent. Set elements must be hashable, so lists/dicts cannot be elements.

## Dictionaries and frequency counts

```python
from collections import Counter

prices = {"apple": 100}
fallback = prices.get("mango", 0)  # 0; does not insert mango
numbers = [1, 1, 2, 3]
counts = Counter(numbers)
top_two = counts.most_common(2)  # [(1, 2), (2, 1)]

manual_counts = {}
for value in numbers:
    manual_counts[value] = manual_counts.get(value, 0) + 1
```

Use `.items()` for key/value pairs, `.keys()` for keys, and `.values()` for values. `most_common()` belongs to `Counter`, not a normal dict. Dictionary keys must be hashable; insertion order is guaranteed in Python 3.7+. Direct lookup of a missing key raises `KeyError`.

## Heaps — priority order

```python
import heapq

heap = [10, 5, 20]
heapq.heapify(heap)  # O(n); changes the list in place
smallest = heapq.heappop(heap)  # 5
heapq.heappush(heap, 3)
next_smallest = heap[0]  # 3

max_heap = [-value for value in [10, 5, 20]]
heapq.heapify(max_heap)
largest = -heapq.heappop(max_heap)  # 20
```

A heap list is not fully sorted. Use negation for a portable numeric max-heap; Python 3.14+ also provides explicit max-heap functions. Peek/pop on an empty heap raises `IndexError`.

## Binary search — sorted input required

```python
from bisect import bisect_left, bisect_right

ordered = [10, 20, 20, 30]
left = bisect_left(ordered, 20)  # 1
right = bisect_right(ordered, 20)  # 3
occurrences = right - left  # 2
found = left < len(ordered) and ordered[left] == 20
```

Bisect returns insertion positions even when the value is absent. Searching is O(log n); inserting into the list is still O(n).

## Strings — immutable

```python
text = "competitive"
match_index = text.find("pet")  # 3; -1 if absent
replaced = text.replace("com", "Com")  # Original stays unchanged
reversed_text = text[::-1]
joined = "".join(["a", "b", "c"])  # "abc"
```

Use `startswith()`, `endswith()`, and `split()` for common checks/parsing. Build strings with `join()` rather than repeated concatenation in a large loop.



## Python Data Structures:
  
PYTHON DATA STRUCTURES:  
    1. Array  
    2. Tuple  
    3. HashMap/Dict  
    4. SortedList  
    5. dequeue

Related: [[python/PYTHON CODE BLOCKS|Prefix sums, GCD/LCM, and bit patterns]] · [[python/syllabus|Python learning plan]].
