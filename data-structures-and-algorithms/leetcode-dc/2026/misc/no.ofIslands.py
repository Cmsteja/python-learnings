

directions = [
    (0, 1),
    (0, -1),
    (-1, 0),
    (1, 0), ]
def main(grid):
    def dfs(r,c):
        if r<0 or r>=n or c<0 or c>=m or grid[r][c]==0:
            return
        grid[r][c]=0 #visited
        for i,j in directions:
            dfs(r+i,c+j)
    m,n = len(grid),len(grid[0])
    ans=0
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1:
                ans+=1
                dfs(i,j)
    return ans
if __name__ =="__main__":
    print(main([[0,1],[1,0]]))