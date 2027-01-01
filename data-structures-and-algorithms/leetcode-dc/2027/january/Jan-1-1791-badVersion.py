def main(nums):
    n = len(nums)
    left, right = 0, n-1
    while left<=right:
        mid = left+(right-left)//2
        if nums[mid+1] and not nums[mid]:
            return mid+1
        elif nums[mid+1] and nums[mid]:
            right = mid-1
        else:
            left = mid+1
    return 0

if __name__ == '__main__':
    print(main([False, False, True, True]))