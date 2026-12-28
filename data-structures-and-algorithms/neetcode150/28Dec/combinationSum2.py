from cgitb import reset
from collections import deque


def main(candidates, target):
    n = len(candidates)
    stack = deque([(target,0,[])])
    res = []
    while stack:
        remaining, start, path = stack.pop()
        if remaining == 0:
            res.append(path)
        for i in range(start, n):
            val = candidates[i]
            if i<n and val==candidates[i-1]:
                continue
            if remaining<val:
                continue
            stack.append((remaining-val,i+1,path+[val]))
    print(res)

if __name__ == '__main__':
    candidates = [2, 2, 5, 6, 7]
    target = 7
    main(candidates, target)