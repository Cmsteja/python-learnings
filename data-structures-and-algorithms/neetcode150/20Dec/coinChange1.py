

def main(amount, coins):
    INF = 10**9
    dp = [INF]*(amount+1)
    dp[0]=0
    for i in coins:
        for j in range(i,amount+1):
            dp[j]= min(dp[j],dp[j-i]+1)
    return dp[amount]
if __name__ == "__main__":
    print(main(9,[1,2,5]))