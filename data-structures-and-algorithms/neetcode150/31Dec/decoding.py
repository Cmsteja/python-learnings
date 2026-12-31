

def main(str):
    n= len(str)
    memo = [-1]*(n)
    def solve(index):
        if index==n:
            return 1
        if memo[index]!=-1:
            return memo[index]
        if str[index]=='0':
            return 0
        ways=solve(index+1)
        if index<n-1 and 10<=int(str[index:index+2])<=26 and str[index]!='0':
            ways+=solve(index+2)
        memo[index]=ways
        return ways

    dp= [0]*(n+1)
    dp[n]=1
    for i in range(n-1,-1, -1):
        if str[i]=='0':
            dp[i]=0
        if str[i]!='0':
            dp[i]+=dp[i+1]
        if i+1<n and 10<=int(str[i:i+2])<=26 and str[i]!='0':
            dp[i]+=dp[i+2]
    return dp[0]



    # return solve(0)


if __name__ =="__main__":
    print(main("12"))