
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def main(root):
    def solve(node, min_val, max_val):
        if node is None:
            return True
        if min_val>=node.val or max_val<=node.val:
            return False
        return solve(node.left, min_val,  node.val) and solve(node.right,node.val, max_val)
    return solve(root, float("-inf"), float("inf"))

if __name__ == "__main__":
    node = TreeNode(2)
    node.left = TreeNode(1)
    node.right =TreeNode(3)
    print(main(node))