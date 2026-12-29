
def main(matrix):
    m,n = len(matrix),len(matrix[0])
    for i in range(n):
        for j in range(0,i+1):
            matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
    for i in range(m):
        matrix[i].reverse()
    print(matrix)

if __name__ == '__main__':
    main([[1,2,3],[4,5,6],[7,8,9]])