def main(nums):
    ans = []
    n = len(nums)
    nums.sort()
    def solve(temp, k):
        if k==n:
            ans.append(temp)
            return
        solve( temp+[nums[k]],k+1)
        nxt = k+1
        while nxt < n and nums[nxt]==nums[k]:
            nxt += 1
        solve( temp,nxt)
    solve([],0)
    return ans



if __name__ == '__main__':
    print(main([1,2,4,5]))
