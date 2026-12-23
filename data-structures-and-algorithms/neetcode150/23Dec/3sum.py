

def main(nums, target):
    n = len(nums)
    nums.sort()
    ans = set()
    for i in range(n-2):
        if i==0 and nums[i]==nums[i-1]:
            continue
        left, right = i+1, n-1
        while left<right:
            sumi = nums[i]+nums[left]+nums[right]
            if sumi==target:
                ans.add((nums[i],nums[left],nums[right]))
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif sumi<target:
                left += 1
            else:
                right -= 1
    return [list(item) for item in ans]


if __name__ == '__main__':
    print(main([-1,0,1,2,-1,-4],0))