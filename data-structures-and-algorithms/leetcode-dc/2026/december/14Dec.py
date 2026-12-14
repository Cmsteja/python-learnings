

def main(grid):
    m,n = len(grid), len(grid[0])
    dp = [[0]*n for _ in range(m)]
    total = 0
    for r in range(m-1,-1,-1):
        for c in range(n):
            if grid[r][c] == 1:
                if r+1<m:
                    left = dp[r+1][c-1] if c-1>=0 else 0
                    mid = dp[r+1][c]
                    right = dp[r+1][c+1] if c+1<n else 0
                    dp[r][c] = min(left, mid, right)+1
                else:
                    dp[r][c]=1
                if dp[r][c]>1:
                    total += dp[r][c]-1
    for r in range(m):
        for c in range(n):
            if grid[r][c]==1:
                if r-1>=0:
                    left = dp[r-1][c-1] if c-1>=0 else 0
                    mid = dp[r-1][c]
                    right = dp[r-1][c+1] if c+1<n else 0
                    dp[r][c] = min(left, mid, right)+1
                else:
                    dp[r][c]=1
                if dp[r][c]>1:
                    total += dp[r][c]-1
    return total


if __name__ == '__main__':
    print(main([[1,1,1],[1,1,1]]))