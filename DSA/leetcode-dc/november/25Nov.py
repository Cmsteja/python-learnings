from collections import Counter


def main(nums):
    n = len(nums)
    left, right = 0, n
    ans = -1
    def check(mid):
        BASE = 100000
        MOD = 10000000
        h1,h2 = 0,0
        for i in nums[:mid]:
            h1 = (h1*BASE+i)%MOD
            h2 = (h2*BASE+i)%MOD

        counts = Counter((h1,h2))
        for i in range(mid, n):
            h1 = (h1-nums[i-mid]*pow(BASE,mid))*BASE+nums[mid]
            h2 = (h2 - nums[i - mid] * pow(BASE, mid)) * BASE + nums[mid]
            counts[(h1,h2)]+=1
        return 1 in counts
    while left<=right:
        mid = (left+right)//2
        if check(mid):
            ans = mid
            right = mid-1
        else:
            left = mid+1
    return ans

if __name__ == "__main__":
    main()