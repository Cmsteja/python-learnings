from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def main(root):
    q = deque()
    q.append((root,0))
    if root is None:
        return []
    arr = []
    while q:
        node, level = q.popleft()
        while len(arr)<level+1:
            arr.append([])
        arr[level].append(node.val)
        if node.left:
            q.append((node.left,level+1))
        if node.right:
            q.append((node.right, level+1))

    print(arr)

if __name__ == "__main__":
    node = TreeNode(2)
    node.left = TreeNode(3)
    node.right = TreeNode(1)
    temp= node.right
    temp.right = TreeNode(4)
    main(node)