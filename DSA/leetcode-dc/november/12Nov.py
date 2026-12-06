


# You are given an array of integers nums.
# Return the length of the longest subarray of nums which is either strictly increasing or strictly decreasing.

def main(nums):
    countIncreasing = 0
    countDecreasing = 0
    temp = 1
    n = len(nums)
    for i in range(n-1):
        if nums[i]<nums[i+1]:
            temp+=1
        else:
            countIncreasing = max(countIncreasing, temp)
            temp = 1
    countIncreasing = max(countIncreasing, temp)
    for i in range(n-1):
        if nums[i]>nums[i+1]:
            temp+=1
        else:
            countDecreasing = max(countDecreasing, temp)
            temp = 1

    return max(countDecreasing, countIncreasing)

if __name__ =="__main__":
    print(main([1,4,3,2,4]))