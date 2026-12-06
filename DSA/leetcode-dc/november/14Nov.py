from itertools import accumulate

from sortedcontainers import SortedList


# You are given an integer array nums and two integers l and r. Your task is to find the minimum sum of a subarray whose size is between l and r (inclusive) and whose sum is greater than 0.
#
# Return the minimum sum of such a subarray. If no such subarray exists, return -1.
#
# A subarray is a contiguous non-empty sequence of elements within an array.

def main(nums, l, r):
    prefix = [0, *accumulate(nums)]
    n = len(nums)
    ans = float('inf')
    for i in range(n):
        for j in range(l,r+1):
            if i+j<n:
                temp = prefix[i+j]-prefix[i]
                if temp>0:
                    ans = min(ans, temp)
    return ans


def mainOptimized(nums, l, r):
    prefix = [0, *accumulate(nums)]
    ans, starts = float('inf'), SortedList()
    for j in range(l, r + 1):
        starts.append(prefix[j-l])
        if j>r:
            starts.remove(prefix[j-r-1])
        k = starts.bisect_left(prefix[j])
        if k:
            ans = min(ans, prefix[j]-starts[k-1])
    return ans

if __name__ == "__main__":
    print(main([3,-2,1,4], 2,2))