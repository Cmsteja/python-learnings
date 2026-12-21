

def main(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for i in coins:
        for j in range(i,amount+1):
            dp[j]+=dp[j-i]
    return dp[amount]
if __name__ == "__main__":
    print(main(9,[1,2,5]))