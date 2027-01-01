from collections import deque


def main(board, word):
    stack = deque()
    m,n = len(board),len(board[0])
    for i in range(m):
        for j in range(n):
            if board[i][j]==word[0]:
                stack.append([i,j,0,frozenset({i, j})])
    t = len(word)
    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    while stack:
        x,y,count,visited = stack.pop()
        if count==t-1:
            return True
        for i,j in directions:
            nx,ny = x+i,y+j
            if 0<=nx<m and 0<=ny<n and board[nx][ny]==word[count+1] and (nx,ny) not in visited:
                stack.append([nx,ny,count+1,visited|{(nx,ny)}])
    return False
if __name__ == '__main__':
    print(main([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]],"ABCCED"))