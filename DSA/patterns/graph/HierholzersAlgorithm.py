
# This is kind of a dfs for a graph where we visit each edge once not like a normal dfs
# in a graph which visit each node at once

from collections import defaultdict

graph = defaultdict(list)
graph[1]= [2,3]
graph[2] = [1]
path = []
def main(node):
    while graph[node]:
        next_node = graph[node].pop()
        main(next_node)
    path.append(node)

if __name__ =="__main__":
    main(1)
    print(path)