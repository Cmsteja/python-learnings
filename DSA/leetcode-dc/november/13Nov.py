from collections import deque


def main(nums, k):
    dq = deque()
    n = len(nums)
    r = n-1
    ans=0
    cost = 0
    for l in range(n-1,-1, -1):
        count = 1
        while dq and dq[0][0]<nums[l]:
            elem, cnt = dq.popleft()
            cost+=(nums[l]-elem)
            count+=cnt
        dq.appendleft((nums[l], count))
        while cost>k:
            cost = cost - (dq[-1][0]-nums[r])
            if dq[-1][1]==0:
                dq.pop()
            r = r-1

        ans+=(r-l)+1
    return ans


if __name__ =="__main__":
    print(main([2, 5, 1, 3], 2))