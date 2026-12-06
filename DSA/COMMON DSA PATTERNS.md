
PATTERNS:
1. Prefix Sum
2. Sliding window
3. Two pointer
4. Fast and Slow pointer
5. linked list order change
6. Top K elements
7. Monotonic Stack
8. Overlapping intervals
9. Binary Search
10. Merge sort implementation
11. Tree traversals:
	1. preorder
	2. postorder
	3. inorder
	4. level order
12. DFS, BFS
13. Greedy
14. DP
15. Graph traversals
	1. Dijkstra's algorithm
16. Union Find
17. Tries( Prefix Trees)
18. Backtracking





#### Merge Sort Implementation:


```
def merge_sort(arr):
	if len(arr)<=1:
		return arr
	mid = len(arr)//2
	left_arr = arr[:mid]
	right_arr = arr[mid+1:]
	return merge(left_arr, right_arr)
	
def merge(left, right):
	result = []
	i=j=0
	while i<len(left) and j<len(right):
		if left[i]<right[j]:
			result.append(left[i])
			i++
		else
			result.append(right[j])
			j++
	result.extend(left[i:])
	result.extend(right[j:])
	return result
```

This uses simple technique of divide and conquer


#### Tree traversals

The pre-order, in-order and post order are DFS and level-order is BFS.
![[Screenshot 2026-05-14 at 10.17.03 AM.png]]
###### PreOrder Traversal [ROOT-LEFT-RIGHT]

The order output for pre order will be: A, B, D, E, C
###### InOrder Traversal [LEFT-ROOT-RIGHT] 

The order output for in order will be: D,B,E,A,C

###### PostOrder Traversal [LEFT-RIGHT-ROOT]
The order output for post order will be: D, E, B, C,A


```
pre_order=[]
in_order = []
post_order = []

def tree_traversal(node):
	if !node:
	 return
	pre_order.append(node.val)
	tree_traversal(node.left)
	in_order.append(node.val)
	tree_traversal(node.right)
	post_order.append(node.val)
```

###### LevelOrder Traversal 
The order output for level order will be: A, B, C, D, E

```
from collections import deque

def level_order_traversal(root):
    if not root:
        return []

    # Use a deque for O(1) pops from the left
    queue = deque([root])
    level_order = []

    while queue:
        # Get the node that arrived first (FIFO)
        node = queue.popleft() 
        level_order.append(node.val)

        # Always add Left before Right to maintain order
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return level_order
			
```


#### GRAPH TRAVERSING ALGORITHMS

###### DFS


The DFS is the depth first search, it is similar logic we use in trees for preorder, inorder and post order traversals

The dfs logic:

```
def dfs(node, visited):
	if node in visited:
		return
	 visited.add(node)
	 for i in graph[node]:
		 dfs(i, visited)
```

```
def dfs_iterative(start_node, graph):
    stack = [start_node]
    visited = set()
    ans = []

    while stack:
        node = stack.pop()
        
        if node not in visited:
            visited.add(node)
            ans.append(node)
            
            # Get neighbors and push to stack
            # We reverse to match the recursive "left-to-right" feel
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)
    return ans
```
###### BFS
BFS - Breadth first search

```
def bfs():
	visited = {start_node} 
	queue = deque([start_node])
	
	while queue:
		node = queue.popleft()
		for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
		
```



###### Common code for BFS and DFS

```
def graph_iteration(graph, start_node, mode="BFS"):
    # We can use a standard list or collections.deque
    # For BFS, we treat it as a queue. For DFS, as a stack.
    container = [start_node]
    visited = set()
    
    while container:
        # SWAP HERE: pop(0) or popleft() for BFS, pop() for DFS
        if mode == "BFS":
            node = container.pop(0) # optimization: use deque.popleft()
        else:
            node = container.pop()  # DFS uses standard stack pop
            
        if node not in visited:
            visited.add(node)
            print(f"Visited: {node}") # Or perform your operation
            
            # Add neighbors
            for neighbor in graph[node]:
                if neighbor not in visited:
                    container.append(neighbor)
```





#### Greedy

