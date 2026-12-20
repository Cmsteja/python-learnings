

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


def optimized(nums):
    n = len(nums)

    def sum_subarray_mins() -> int:
        stack = []  # stores indices, increasing values
        total = 0
        for i in range(n + 1):
            cur = nums[i] if i < n else float("-inf")
            while stack and nums[stack[-1]] > cur:
                mid = stack.pop()
                left = mid - stack[-1] if stack else mid + 1
                right = i - mid
                total += nums[mid] * left * right
            stack.append(i)
        return total

    def sum_subarray_maxs() -> int:
        stack = []  # stores indices, decreasing values
        total = 0
        for i in range(n + 1):
            cur = nums[i] if i < n else float("inf")
            while stack and nums[stack[-1]] < cur:
                mid = stack.pop()
                left = mid - stack[-1] if stack else mid + 1
                right = i - mid
                total += nums[mid] * left * right
            stack.append(i)
        return total

    return sum_subarray_maxs() - sum_subarray_mins()



if __name__ == "__main__":
    print(main([1,2,3]
))