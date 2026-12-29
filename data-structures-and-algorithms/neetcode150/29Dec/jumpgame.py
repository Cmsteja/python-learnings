import os
def main(nums):
    n = len(nums)
    if n==1:
        return True
    maxi = 0
    for i in range(0,n):
        if i>maxi:
            return False
        maxi = max(nums[i]+i, maxi)
        if maxi>=n-1:
            return True
    return False


if __name__ == '__main__':
    print(main([3,2,1,0,4]))
