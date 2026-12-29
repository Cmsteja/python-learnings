

def main(n, edges, score):
    preq = [0 for _ in range(n)]
    for u,v in edges:
        preq[v]|=(1<<u)
    all_masked = (1<<n)-1
#     Bit mask DP
    memo = [-1]*(1<<n)
    def solve(mask):
        if mask==all_masked:
            return 0
        if memo[mask]!=-1:
            return memo[mask]
        pos= bin(mask).count('1')+1
        best = 0
        for i in range(n):
            if mask & (1<<i):
                continue
            if preq[i] & mask ==preq[i]:
                next_mask = mask|(1<<i)
                best = max(best, pos*score[i]+solve(next_mask))
        memo[mask]=best
        return best
    # return solve(0)
    total_states = (1<<n)
    dp = [-1 for _ in range(total_states)]
    dp[0] = 0
    for mask in range(total_states):
        if dp[mask]==-1:
            continue
        pos = bin(mask).count('1') + 1
        for v in range(n):
            if not (mask & (1<<v)) and mask&preq[v]==preq[v]:
                new_mask =mask | (1 << v)
                dp[new_mask]=max(dp[new_mask],( pos * score[v]) + dp[mask])
    return dp[total_states-1]



if __name__ == '__main__':
    print(main(2,[[0,1]],[2,3]))