
n=0
str = "sfsd"

def main(s, k):
    n = len(s)
    divisors = [[] for _ in range(n)]
    for i in range(1,n+1):
        for j in range(1, n//2+1, 1):
            if i%j==0:
                divisors[i-1].append(j)


    INF = float("inf")
    cost = [[INF for i in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(i,n):
            divisor = divisors[j-i]
            best = INF
            for k in divisor:
                for offset in range(k):
                    left = 0
                    right = offset - 1
                    changes = 0
                    while left < right:
                        if s[left] != s[right]:
                            changes += 1
                        left += 1
                        right -= 1
                    best = min(best, changes)
            cost[i][j] =best
    print(cost)
    return cost[n-1][n-1]


def minimumChanges( s: str, k: int) -> int:
    n = len(s)
    INF = float('inf')

    cost_memo = [[-1] * n for _ in range(n)]
    memo = [[-1] * (k + 1) for _ in range(n + 1)]

    def get_cost(i: int, j: int) -> int:
        if cost_memo[i][j] != -1:
            return cost_memo[i][j]

        length = j - i + 1
        min_cost = INF

        for d in range(1, length):
            if length % d != 0:
                continue

            cost = 0
            for group in range(d):
                l = i + group
                r = l + (length // d - 1) * d

                while l < r:
                    if s[l] != s[r]:
                        cost += 1
                    l += d
                    r -= d

            min_cost = min(min_cost, cost)

        cost_memo[i][j] = min_cost
        return min_cost

    def solve(start: int, rem_k: int) -> int:
        if rem_k == 0:
            return 0 if start == n else INF

        # Early return if remaining characters aren't enough (each piece needs length >= 2)
        if start + 2 * rem_k > n:
            return INF

        if memo[start][rem_k] != -1:
            return memo[start][rem_k]

        result = INF

        for end in range(start + 1, n):
            remaining_cost = solve(end + 1, rem_k - 1)
            if remaining_cost == INF:
                continue

            curr_cost = get_cost(start, end) + remaining_cost
            if curr_cost < result:
                result = curr_cost

        memo[start][rem_k] = result
        print(memo)
        return result


    return solve(0, k)


def minimumChanges2(s,k):
    n = len(s)
    INF = float("inf")
    # costMemo = [[INF for _ in range(n+1)] for _ in range(n+1)]

    def getCost(start, end):
        length = end-start+1
        min_cost = INF
        for i in range(1, length//2+1):
            if length%i==0:
                cost = 0
                for group in range(i):
                    l = start + group
                    r = l + (length // i - 1) * i

                    while l < r:
                        if s[l] != s[r]:
                            cost += 1
                        l += i
                        r -= i

                min_cost = min(min_cost, cost)
        print(min_cost)
        return min_cost
    def solve(start,rem_k):
        if rem_k==0:
            if start == n:
                return 0
            else:
                return INF

        if start+2*rem_k>n:
            return INF
        result  = INF
        for end in range(start+1, n):
            remainingCost = solve(end+1, rem_k-1)
            if remainingCost==INF:
                continue
            curr_cost = getCost(start, end)+remainingCost
            result = min(result,curr_cost)
        return result
    return solve(0, k)




if __name__ == "__main__":
    print(minimumChanges2("abcdefg", 1))