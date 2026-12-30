
def main(intervals):
    n = len(intervals)
    i=0
    ans = []
    while i<n:
        start = intervals[i][0]
        end = intervals[i][1]
        while i<n-1 and intervals[i+1][0]<=end:
            end = max(end,intervals[i+1][1])
            i+=1
        ans.append([start,end])
        i+=1
    return ans

if __name__ == '__main__':
    print(main( [[1, 10], [2, 3], [4, 5]]))
