


def main(parent, s):
    n = len(parent)
    arr = [-1]*26
    tree = [[]for _ in range(n)]
    for i in range(1,n):
        tree[parent[i]].append(i)


    def recursion(node):
        value = ord(s[node])-ord('a')
        nearest_ancestor = arr[value]
        if nearest_ancestor>=0:
            parent[node] = nearest_ancestor
        if not tree[node]:
            return
        arr[value] = node
        for child in tree[node]:
            recursion(child)
        arr[node] = nearest_ancestor
    recursion(0)
    tree = [[] for _ in range(n)]
    for i in range(1, n):
        tree[parent[i]].append(i)
    print(tree)
    ans = [1]*n
    def getsize(node):
        for child in tree[node]:
            ans[node]+=getsize(child)
        return ans[node]
    getsize(0)
    print(ans)
    return ans


if __name__ == "__main__":
    main([-1,0,0,1,1,1],"abaabc")