

def main(grid):
    m, n  = len(grid), len(grid[0])
    row = [0]* m
    col = [0]*n
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1:
                row[i]+=1
                col[j]+=1
    ans =0
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1 and (row[i]>1 or col[j]>1):
                ans+=1
    return ans


def main2(grid):
    m, n = len(grid), len(grid[0])
    ans = set()
    for i in range(m):
        temp = set()
        for j in range(n):
            if grid[i][j]==1:
                temp.add((i, j))
        if len(temp)>1:
            ans = ans.union(temp)
    for j in range(n):
        temp = set()
        for i in range(m):
            if grid[i][j]==1:
                temp.add((i,j))
        if len(temp)>1:
            ans = ans.union(temp)
    return len(ans)


if __name__ =="__main__":
    print(main([[1,0],[0,1]]))