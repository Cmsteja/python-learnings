

def lcs(s1, s2):
    n1 = len(s1)
    n2 = len(s2)

    dp = [["" for _ in range(n1+1) ] for _ in range(n2+1)]
    print(dp)
    print(n1,n2)
    ans = []

    for i in range(1,n2+1):
        for j in range(1,n1+1):
            if s2[i-1]==s1[j-1]:
                dp[i][j] = dp[i-1][j-1]+s1[j-1]
            else:
                # if len(dp[i][j-1])>len(dp[i-1][j]):
                #     dp[i][j] = dp[i][j - 1]
                # else:
                #     dp[i][j] =
                dp[i][j]= dp[i][j-1] if len(dp[i][j-1])>len(dp[i-1][j]) else dp[i-1][j]

    # print(dp)
    print( dp[n2][n1])




if __name__ == "__main__":
    lcs("SHINCHAN","NOHARAAA")