

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    level = 0
    def main(self, root):

        def solve(node):
            if node is None:
                return 0
            l = solve(node.left)+1
            r = solve(node.right)+1
            self.level = max(self.level,l+r-2)
            return max(l,r)
        solve(root)
        return self.level

if __name__ == "__main__":
    test = TreeNode(1)
    test.left = TreeNode(2)
    test.right = TreeNode(3)
    sol = Solution()
    print(sol.main(test))