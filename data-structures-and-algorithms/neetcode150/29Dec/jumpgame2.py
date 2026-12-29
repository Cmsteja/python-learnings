
def main(nums):
    maxi, curr = 0,0
    n = len(nums)
    jumps =0
    for i in range(n):
        maxi = max(maxi, i + nums[i])
        if maxi>=n-1:
            jumps += 1
            break
        if curr==i:
            jumps += 1
            curr=maxi
    print(jumps)

if __name__ == "__main__":
    main([2,3,1,1,4])