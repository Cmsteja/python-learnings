


def main(arr):
    n = len(arr)
    arr.sort()
    dp = [[1,1] for _ in range(n)]
    ans =1
    for i in range(1,n):
        diff = arr[i]-arr[i-1]

        dp[i][0]=max(dp[i-1][0]+1 if diff==1 else 1, dp[i-1][1] if diff==2 else 1, dp[i-1][0] if diff==0 else 1)
        dp[i][1] = max(dp[i-1][0]+1 if diff==0 else 1, dp[i-1][1]+1 if diff==1 else 1)
        ans = max(ans, dp[i][0], dp[i][1])
    return ans


if __name__ == "__main__":
    print(main([13,4,5,1]))