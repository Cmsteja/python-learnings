

def main(matrix):
    ans=[]
    left, right, top, bot = 0, len(matrix[0])-1, 0, len(matrix)-1
    while left <= right:
        for i in range(left, right+1):
            if left>right:
                break
            ans.append(matrix[top][i])
        top+=1
        for i in range(top, bot+1):
            if top>bot:
                break
            ans.append(matrix[i][right])
        right-=1
        for i in range(right, left-1, -1):
            if left>right:
                break
            ans.append(matrix[bot][i])
        bot-=1
        for i in range(bot, top-1, -1):
            if bot>right:
                break
            ans.append(matrix[i][left])
        left+=1
    print(ans)

if __name__ == '__main__':
    main([[1,2,3],[4,5,6],[7,8,9]])
