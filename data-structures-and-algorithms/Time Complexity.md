

|                 |                              |                                                                           |
| --------------- | ---------------------------- | ------------------------------------------------------------------------- |
| Range of N      | Maximum Time Complexity O(⋅) | Typical Algorithms / Approaches                                           |
| N <= 10or12     | O(N!) or O(N22N)             | Backtracking, Permutations, TSP (Dynamic Programming with Bitmask)        |
| N <= 20or22     | O(2N)                        | Subset generation, Meet-in-the-middle (O(2N/2)), Bitmask DP               |
| N<=100          | O(N4)                        | Floyd-Warshall variants, 4-nested loops                                   |
| N<=500          | O(N3)                        | Floyd-Warshall, Matrix multiplication, 3D Dynamic Programming             |
| N<=2,000to5,000 | O(N2)                        | Nested loops, 2D Dynamic Programming, O(N2) graph algorithms              |
| N<=10^5to2*10^5 | O(NN)                        | Sorting, Segment Trees, Fenwick Trees, Priority Queues, Binary Search     |
| N<=10^6         | O(N)                         | Linear scan, Two Pointers, Sliding Window, Prefix Sums, Hash <br><br>Maps |
| N<=10^8         | O(N) or O(N)                 | Fast I/O linear scans, Prime Sieve, Square Root Decomposition             |
| N<=10^12or10^18 | O(N) or O(1)                 | Binary Search on answer, Fast Exponentiation, Math / Geometry, GCD        |
