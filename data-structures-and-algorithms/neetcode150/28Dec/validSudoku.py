def main(board):
    n = len(board)
#     row validation
    for i in range(n):
        arr = [0]*10
        for j in range(n):
            if board[i][j]!='.':
                if arr[int(board[i][j])]==1:
                    return False
                arr[int(board[i][j])]=1

    for j in range(n):
        arr = [0]*10
        for i in range(n):
            if board[i][j]!='.':
                if arr[int(board[i][j])]==1:
                    return False
                arr[int(board[i][j])]=1


    for i in range(0,n,3):
        for j in range(0,n,3):
            arr = [0]*10
            for k in range(i,i+3):
                for l in range(j,j+3):
                    if board[k][l]!='.':
                        if arr[int(board[k][l])]==1:
                            return False
                        arr[int(board[k][l])]=1
    return True



if __name__ == "__main__":
    print(    main([["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]))