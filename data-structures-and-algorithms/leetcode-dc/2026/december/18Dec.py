from itertools import accumulate


def main(nums, cost, k):
    n = len(nums)
    pref_nums = [0, *accumulate(nums)]
    pref_costs = [0, *accumulate(cost)]
    dp = [-1]*(n+1)
    dp[n]=0
    for l in range(n-1,-1,-1):
        best = float('inf')
        rem_cost = pref_costs[n]- pref_costs[l]
        for r in range(l,n):
            cost = pref_costs[r+1]- pref_costs[l]
            tot_cost = cost*pref_nums[r+1]+(k*rem_cost)
            best = min(best, tot_cost+dp[r+1])
        dp[l] = best
    return dp[0]


def test(nums, cost, k):
    n = len(nums)
    pref_nums = [0, *accumulate(nums)]
    pref_costs = [0, *accumulate(cost)]
    memo = [-1]*(n+1)
    def solve(l):
        best = float('inf')
        if l==n:
            return 0
        if memo[l]!=-1:
            return memo[l]
        rem_cost = pref_costs[n]- pref_costs[l]
        for r in range(l,n):
            subarray_cost = pref_costs[r+1]- pref_costs[l]
            tot_cost = subarray_cost*pref_nums[r+1]+(k*rem_cost)
            best = min(best, tot_cost+solve(r+1))
        memo[l] = best
        return best
    return solve(0)

if __name__ == '__main__':
    print(test([3,1,4],[4,6,6],1))