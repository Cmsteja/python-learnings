

def main(nums):
    n = len(nums)
    ans =0
    for l in range(n):
        min_arr, max_arr = nums[l], nums[l]
        for r in range(l,n):
            if nums[r] > max_arr:
                max_arr = nums[r]
            if nums[l]<min_arr:
                min_arr = nums[l]
            ans+=max_arr-min_arr
    return ans


if __name__ == "__main__":
    print(main([1,2,3]
))