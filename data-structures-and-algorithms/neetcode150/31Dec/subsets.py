

def main(nums):
    ans = []
    n=len(nums)
    def solve(k,temp):
        if k ==n:
            ans.append(temp)
            return
        solve(k+1, temp+[nums[k]])
        solve(k+1, temp)
    solve(0, [])
    return ans

if __name__ == '__main__':
    print(main([1,2,4,5,6]))