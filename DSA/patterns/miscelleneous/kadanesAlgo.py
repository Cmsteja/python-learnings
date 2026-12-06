

# This is used to calculate the maximum sum of an contiguous subArra
def kadanesAlgo(nums):
    curr_sum = nums[0]
    max_sum = nums[0]
    n = len(nums)
    for i in range(1,n):
        curr_sum = max(nums[i], curr_sum+nums[i])
        max_sum = max(curr_sum,max_sum)
    print(max_sum)



if __name__=="__main__":
    kadanesAlgo([-2, 1, -3, 4, -1, 2, 1, -5, 4])