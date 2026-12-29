
def main(n):
    ans = []
    board = [['.' for _ in range(n)] for _ in range(n)]
    cols = set()
    diags = set()
    antidiags = set()
    def backtrack(row):
        if row == n:
            ans.append(["".join(r) for r in board])
            return
        for col in range(n):
            d1,d2 = row-col, col+row
            if col in cols or d1 in diags or d2 in antidiags:
                continue
            cols.add(col)
            diags.add(d1)
            antidiags.add(d2)
            board[row][col] = 'Q'
            backtrack(row+1)
            board[row][col] = '.'
            cols.remove(col)
            diags.remove(d1)
            antidiags.remove(d2)
    backtrack(0)
    print(ans)
    return ans

if __name__ == '__main__':
    main(8)