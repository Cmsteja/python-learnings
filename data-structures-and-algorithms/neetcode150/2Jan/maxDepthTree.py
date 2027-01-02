from collections import deque


def main(root):
    maxi = 0
    q = deque((root,0))
    while q:
        node, level = q.popleft()
        maxi = max(maxi, level)
        if node.left:
            q.append((node.left, level+1))

        if node.right:
            q.append((node.right, level+1))
    return maxi


if __name__ == "__main__":
    main()