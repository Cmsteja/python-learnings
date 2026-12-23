from collections import deque


def main(grid):
    m, n = len(grid), len(grid[0])
    ans = [[float('inf') for _ in range(n)] for _ in range(m)]
    q = deque()
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                q.append([i,j,0])

    while q:
        x,y,count = q.popleft()
        if ans[x][y]!=float('inf'):
            ans[x][y] = min(ans[x][y],count)
            continue
        ans[x][y] = min(ans[x][y], count)
        for i,j in directions:
            if 0<=x+i<m and 0<=y+j<n:
                if grid[x+i][y+j]==1:
                    q.append([x+i,y+j,count+1])
    fin_ans=-1
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1 or grid[i][j]==2:
                if ans[i][j]==float('inf'):
                    return -1
                else:
                    fin_ans = max(fin_ans,ans[i][j])
            else:
                fin_ans = max(fin_ans,0)
    return fin_ans



if __name__ == "__main__":
    print(main([[2,1,1],[1,1,0],[0,1,1]]))