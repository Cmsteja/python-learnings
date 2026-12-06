import math


# You are given an array of positive integers nums.
#
# An array arr is called product equivalent if prod(arr) == lcm(arr) * gcd(arr), where:
#
# prod(arr) is the product of all elements of arr.
# gcd(arr) is the GCD of all elements of arr.
# lcm(arr) is the LCM of all elements of arr.
# Return the length of the longest product equivalent subarray of nums.

def main(nums):
    n = len(nums)
    max_prod = math.lcm(*nums)*math.gcd(*nums)
    max_len = 2 if n>1 else 1
    for i in range(n):
        curr_prod = nums[i]
        curr_lcm = nums[i]
        curr_gcd = nums[i]
        for j in range(i+1,n):
            curr_prod = curr_prod*nums[j]
            curr_lcm = math.lcm(curr_lcm,nums[j])
            curr_gcd = math.gcd(curr_gcd,nums[j])
            if curr_prod == curr_lcm* curr_gcd:
                max_len = max(max_len,j-i+1)
            else:
                if curr_prod>max_prod:
                    break
    return max_len

if __name__ == "__main__":
    print(main([1,2,1,2,1,1,1]))