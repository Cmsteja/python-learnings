from collections import deque


def main(nums):
    stack = deque([([])])
    n= len(nums)
    res= []

    while stack:
        items = stack.pop()
        if len(items) == n:
            res.append(items)
            continue
        for i in range(0,n):
            if nums[i] in items:
                continue
            stack.append(items+[nums[i]])
    print(res)
if __name__ == "__main__":
    main([1,2,3])