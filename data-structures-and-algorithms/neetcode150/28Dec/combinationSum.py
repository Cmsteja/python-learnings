from collections import deque


def main(candidates, target):
    n = len(candidates)
    candidates.sort()
    stack = deque([(target,0,[])])
    res =[]
    while stack:
        remaining, start, path = stack.pop()
        if remaining == 0:
            res.append(path)
        for i in range(start, n):
            val = candidates[i]
            if val>remaining:
                continue
            stack.append((remaining-val, i+1, [val]+path))
    print(res)


if __name__ == "__main__":
    candidates = [2,2,5,6,7]
    target = 7
    main(candidates, target)