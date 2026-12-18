from json.decoder import NaN


def main(nums):
    n = len(nums)
    d = [NaN]*(n+1)
    for i in range(1, n):
        d[i]=nums[i]-nums[i-1]

    m = len(d)
    left = [1]*m
    right = [1]*m
    for i in range(1, m):
        if d[i]==d[i-1]:
            left[i] = left[i-1]+1
    for j in range(m-2, -1, -1):
        if d[j]==d[j+1]:
            right[j] = right[j-1]+1
    ans = max(left)+1
    for i in range(1,m-2):
        s = d[i+1]+d[i]
        l = left[i-1] if 2*d[i-1]==s else 0
        r = right[i+2] if 2*d[i+2]==s else 0
        # Here the logic is that s = nums[i+1]-nums[i-1] so now if the d[i-1]*2==s
        # it means that you sum the max length till the index i-1 possible +2
        # if the d[i+2]*2==s it means that the max length possible starting from the index i+1 possible
        ans = max(ans, 2+l+r)
        mp= {}
        mp.get()
    return min(ans,n-1)+1



if __name__ == "__main__":
    print(main([9,7,5,10,1]))