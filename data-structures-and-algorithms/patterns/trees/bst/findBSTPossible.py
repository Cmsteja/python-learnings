from idlelib.tree import TreeNode


class Node:
    def __init__(self, val,left,right):
        self.val = val
        self.left = left
        self.right = right




def getTree(start, end):
    ans = []
    if start > end:
        return [None]
    if start == end:
        return [start]
    for i in range(start, end):
        left_subTrees = getTree(start, i-1)
        right_subTrees = getTree(i+1, end)
        for left in left_subTrees:
            for right in right_subTrees:
                root = Node(i, left, right)
                root.left  = left
                root.right = right
                ans.append(root)
    print(ans)
    return ans
def main(n):
    return getTree(1,n)

if __name__ == "__main__":
    print(main(5))