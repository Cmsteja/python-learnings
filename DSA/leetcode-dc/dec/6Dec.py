from collections import defaultdict


def main(pairs):
    graph = defaultdict(list)
    in_deg = defaultdict(int)
    out_deg = defaultdict(int)
    for u, v in pairs:
        graph[u].append(v)
        in_deg[v]+=1
        out_deg[u]+=1
    start = pairs[0][0]
    for node in out_deg:
        if out_deg[node]-in_deg[node]==1:
            start = node
            break

    path = []
    def dfs(curr):
        while graph[curr]:
            next_node = graph[curr].pop()
            dfs(next_node)
        path.append(curr)
    dfs(start)
    path.reverse()
    return [[path[i],path[i+1]] for i in range(len(path)-1)]


if __name__ == "__main__":
    print(main([[5,1],[4,5],[11,9],[9,4]]))