from grandalf.utils import Dot


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def main(root, subRoot):
    def isSame(node1, node2):
        if node1==None and node2==None:
            return True
        if node1==None or node2==None:
            return False
        if node1.val != node2.val:
            return False
        return isSame(node1.left, node2.left) and isSame(node1.right, node2.right)

    def solve(node):
        if node is None:
            return False
        if isSame(node, subRoot):
            return True
        return solve(node.left) or solve(node.right)
    return solve(root)


if __name__ == '__main__':
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    subRoot = TreeNode(4)

    subRoot.left = TreeNode(3)

    print(main(root,subRoot))