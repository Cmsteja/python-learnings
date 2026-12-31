def main(matrix, target):
    m,n = len(matrix), len(matrix[0])
    left,right = 0, m*n-1
    while left < right:
        mid = left+ (right-left)//2
        val = matrix[mid//n][mid%n]
        if val == target:
            return True
        elif val > target:
            right=mid-1
        else:
            left=mid+1


    return False
if __name__ == '__main__':
    print(main([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 1))