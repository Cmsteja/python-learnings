
def main(height):
    def monotonicstack(nums):
        n = len(nums)
        res = [-1]*n
        maxi=0
        for i in range(n):
            maxi=max(maxi,nums[i])
            res[i]=maxi
        return res
    res1 = monotonicstack(height)
    res2 = monotonicstack(height[::-1])
    res2.reverse()
    n = len(height)
    ans = 0
    for i in range(n):
        ans+=min(res1[i],res2[i])-height[i]
    print(ans)

if __name__ == '__main__':
    height = [2,1,5,3,6,4]
    main(height)