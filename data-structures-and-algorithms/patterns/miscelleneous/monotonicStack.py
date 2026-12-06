


# Given an array [2, 1, 2, 4, 3],
# find the first number to the right of each element that is strictly greater than it. If none exists, output -1.


# You have to think of monotonic stack whenever they asked the next greater or smaller element.
def monotonicStack(nums):
    stack = []
    n = len(nums)
    res = [-1]*n
    for i in range(n):
        while stack and nums[i]>nums[stack[-1]]:
            index = stack.pop()
            res[index] = nums[i]
        stack.append(i)
    return res


if __name__  == "__main__":
    nums = [3,24,123,1]
    print(monotonicStack(nums))