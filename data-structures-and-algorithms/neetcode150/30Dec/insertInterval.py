
def main(intervals, newInterval):
    n = len(intervals)
    ans = []
    left, right = newInterval[0], newInterval[1]
    i=0
    while i<n and left>intervals[i][1]:
        ans.append(intervals[i])
        i+=1
    while i<n and right>=intervals[i][0]:
        left = min(left, intervals[i][0])
        right = max(right, intervals[i][1])
        i+=1
    ans.append([left,right])
    while i<n and right<intervals[i][0]:
        ans.append(intervals[i])
        i+=1
    return ans

if __name__ == '__main__':
    print(main([[1,3],[6,9]],[0,8]))
