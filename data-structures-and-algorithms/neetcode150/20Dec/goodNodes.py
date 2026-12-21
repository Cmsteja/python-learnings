from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    @staticmethod
    def build_tree(values):
        if not values or values[0] is None:
            return None

        root = TreeNode(values[0])
        queue = deque([root])
        i = 1

        while queue and i < len(values):
            node = queue.popleft()

            # Assign left child
            if i < len(values) and values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1

            # Assign right child
            if i < len(values) and values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1

        return root

    @staticmethod
    def level_order(root):
        if root is None:
            return []
        result = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                result.append(None)
                continue
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        while result and result[-1] is None:
            result.pop()
        return result


def good_nodes(root):
    count = 0

    def solve(node, maxi):
        nonlocal count
        if node is None:
            return
        if node.val >= maxi:
            maxi = node.val
            count += 1
        solve(node.left, maxi)
        solve(node.right, maxi)

    if root is not None:
        solve(root, root.val)
    return count


if __name__ == '__main__':
    root = TreeNode.build_tree([3, 1, 4, 3, None, 1, 5])
    print(TreeNode.level_order(root))
    print(good_nodes(root))
