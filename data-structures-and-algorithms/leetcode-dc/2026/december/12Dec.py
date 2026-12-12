

def main(nums):
    nums.sort()
    n = len(nums)
    for i in range(n):
        nums[i]=abs(nums[i])
    return nums[n-1]*nums[n-2]*10**5

if __name__ =="__main__":
    main([-3,42,-23])