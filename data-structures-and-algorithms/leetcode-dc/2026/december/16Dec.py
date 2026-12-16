

# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

def main(nums):
    n = len(nums)
    pref, suf = [1]*n,[1]*n
    for i in range(1,n):
        if nums[i]>=nums[i-1]:
            pref[i]=pref[i-1]+1

    for j in range(n-2,-1,-1):
        if nums[j]<=nums[j+1]:
            suf[j]=suf[j+1]+1
    print(suf)
    print(pref)
    ans = max(pref)
    for i in range(n):
        l_len = pref[i - 1] if i > 0 else 0
        r_len = suf[i + 1] if i < n - 1 else 0
        if 0 < i < n-1 and nums[i - 1]<=nums[i + 1]:
            ans = max(ans, l_len+1+r_len)
        else:
            ans = max(ans, l_len+1, r_len+1)


    return ans


if __name__ == '__main__':
   print(main([1,2,3,1,2]))