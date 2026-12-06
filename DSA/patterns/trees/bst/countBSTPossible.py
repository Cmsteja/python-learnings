
# for a value n, how many bst's are possible with node values as 1,2,3,... n
# Remember Catalan Number Cn+1 = 2nCn * Cn ==> Cn+1= Cn-1 *(4n-2)/n+1



def main(n):
    dp = [0]*(n+1)
    dp[1]=1
    dp[0]=0
    for i in range(2,n+1):
        dp[i] = dp[i-1]*(4*(i-1)-2)//i
    print(dp)
    return dp[n]

if __name__ == "__main__":
    main(10)
