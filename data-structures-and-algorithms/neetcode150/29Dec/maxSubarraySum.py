
def main(nums):
    maxi, curr = nums[0],nums[0]
    for i in range (1,len(nums)):
        curr = max(curr+nums[i],nums[i])
        maxi = max(maxi,curr)
    return maxi

if __name__ == '__main__':
    print(    main([-2,1,-3,4,-1,2,1,-5,4]))