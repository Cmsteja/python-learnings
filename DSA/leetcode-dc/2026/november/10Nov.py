


def main(n, costs):
    dp = [float("inf") for _ in range(n+1)]
    dp[0]=0
    for i in range(n+1):
        if dp[i]==float('inf'):
            continue
        for step_size in range(1,4):
            next_step = i+step_size
            if next_step<=n:
                jump_cost = step_size**2
                tot_cost = jump_cost+costs[next_step-1]
                dp[next_step]=min(dp[next_step], dp[i]+tot_cost)
    print(dp)
    return dp[n]

if __name__ == "__main__":
    main(4,[1,2,3,4])
    main(3, [9,8,3])
    main(4, [5,1,6,2])