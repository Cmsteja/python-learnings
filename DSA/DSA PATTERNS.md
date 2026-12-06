
**

# Essential Algorithmic Patterns for Coding Interviews

Mastering algorithmic patterns allows candidates to recognize recurring problem structures and solve new interview questions efficiently. Below is a comprehensive guide covering key algorithmic patterns, complete with descriptions, time and space complexities, and classic interview problems.

## 1. Array & Subarray Patterns

|Pattern / Algorithm|Core Concept|Time Complexity|Space Complexity|Classic Problems|
|---|---|---|---|---|
|Kadane's Algorithm|Tracks local dynamic maximums to find the maximum sum contiguous subarray in linear time.|O(n)|O(1)|Maximum Subarray, Maximum Product Subarray|
|Sliding Window|Maintains a window of elements using left and right pointers to track running constraints.|O(n)|O(1) or O(k)|Longest Substring Without Repeating Characters, Minimum Window Substring|
|Two Pointers|Uses two indices moving toward each other or in parallel to process sorted data structures.|O(n)|O(1)|Two Sum II, 3Sum, Container With Most Water, Trapping Rain Water|
|Prefix Sum + Hash Map|Precomputes cumulative sums to perform O(1) range queries and detect subarray sums equal to a target.|O(n)|O(n)|Subarray Sum Equals K, Contiguous Array|
|Dutch National Flag|Three-way partitioning algorithm that segregates elements using low, mid, and high pointers in a single pass.|O(n)|O(1)|Sort Colors|
|Cyclic Sort|Places elements at their correct zero-based indices iteratively for array values bounded within 1 to n.|O(n)|O(1)|Find the Missing Number, Find All Duplicates in an Array|
|HIstogram Leveling / Priority Flattening|||||

  

|   |   |   |   |
|---|---|---|---|
|## Histogram Leveling|## Shave peaks / fill valleys using K ops|## O(N+max_val)|## K109, max_val105|
|## Binary Search on Answer|## Find global threshold / leveled height|## O(N(max_val))|## K109, max_val1018|
|## Bucket / Frequency Sorting|## Group items into O(1) lookup slots|## O(N)|## Frequency counts / bounded ranges|
|## Monotonic Stack|## Find area / boundaries between peaks|## O(N)|## Looking for Next Greater Element / Enclosed Valleys|

  

## 2. Graph & Minimum Spanning Tree (MST) Algorithms

|Algorithm|Graph Type|Primary Data Structures|Key Use Case|
|---|---|---|---|
|Prim's Algorithm|Weighted, Undirected|Priority Queue (Min-Heap), Adjacency List|Constructs a Minimum Spanning Tree starting from an arbitrary root node.|
|Kruskal's Algorithm|Weighted, Undirected|Disjoint Set Union (DSU / Union-Find)|Sorts all edges by weight and incrementally connects components to form an MST.|
|Dijkstra's Algorithm|Weighted (Non-negative)|Min-Heap, Distance Array|Calculates single-source shortest path to all nodes.|
|Topological Sort (Kahn's)|Directed Acyclic Graph (DAG)|Queue, In-degree Array|Resolves order of dependencies among tasks/nodes.|

## 3. Linked List Patterns

- Fast & Slow Pointers (Floyd's Cycle Detection): Uses two pointers running at 1x and 2x speeds to detect cycles or pinpoint the midpoint of a linked list in O(n) time and O(1) space.
    
- In-Place Reversal: Modifies pointer references iteratively without constructing new nodes to reverse portions or all of a linked list in O(n) time and O(1) space.
    

## 4. Dynamic Programming & Binary Search

### Dynamic Programming Patterns

- 0/1 Knapsack: Decides whether to include or exclude an item based on remaining capacity constraints. Solved using 1D or 2D DP arrays.
    
- Longest Common Subsequence (LCS): Compares two strings using matrix DP to compute matching sequence lengths.
    
- Longest Increasing Subsequence (LIS): Tracks longest growing sequences in O(n2) via DP or O(n log n) using patience sorting with binary search.
    

### Binary Search Patterns

- Binary Search on Answer Space: Used when searching over a monotonic target domain (e.g., finding minimum required capacity, speed, or allocation threshold).
    

**