# 2088. Count Fertile Pyramids in a Land
#
# A farmer has a rectangular grid of land with m rows and n columns that can be divided into unit cells. Each cell is either fertile (represented by a 1) or barren (represented by a 0). All cells outside the grid are considered barren.
#
# A pyramidal plot of land can be defined as a set of cells with the following criteria:
#
# The number of cells in the set has to be greater than 1 and all cells must be fertile.
# The apex of a pyramid is the topmost cell of the pyramid. The height of a pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r <= i <= r + h - 1 and c - (i - r) <= j <= c + (i - r).
# An inverse pyramidal plot of land can be defined as a set of cells with similar criteria:
#
# The number of cells in the set has to be greater than 1 and all cells must be fertile.
# The apex of an inverse pyramid is the bottommost cell of the inverse pyramid. The height of an inverse pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r - h + 1 <= i <= r and c - (r - i) <= j <= c + (r - i).
# Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.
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