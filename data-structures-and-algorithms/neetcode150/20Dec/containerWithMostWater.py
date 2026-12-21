

def main(heights):
    n = len(heights)
    arr = [float('inf')] * n
    maxi1 = heights[0]
    maxi2 = heights[n-1]
    for i in range(0, n):
        if heights[i] > maxi1:
            maxi1 = heights[i]
        if heights[n - 1 - i] > maxi2:
            maxi2 = heights[n - 1 - i]
        arr[i] = min(arr[i], maxi1)
        arr[n - 1 - i] = min(arr[n - 1 - i], maxi2)
    l,r = 0,n-1
    ans = 0

    while l < r:
        temp_ans = min(arr[r],arr[l])*(r-l)
        ans = max(ans,temp_ans)
        if arr[l] < arr[r]:
            l = l + 1
        else:
            r = r - 1
    return ans


if __name__ == "__main__":
     print(main([1,8,6,2,5,4,8,3,7]))
     print(main([1, 1]))