
def main(arr):
    arr.sort()
    n = len(arr)
    sum = 0
    if n<=3:
        return 0
    for i in range(2, n-2):
        sum+=arr[i]
    return min(getMinavg(arr[:], sum, n), getMaxavg(arr[:], sum, n))

def getMinavg(arr, sum, n):
    avg1 = (sum + arr[n - 2] + arr[n-1]) // (n - 2) if n>3 else (arr[n-1])//n-2
    arr[0] = avg1
    arr[1] = avg1
    arr.sort()
    print(arr)
    return abs(arr[n-1]-arr[0])

def getMaxavg(arr, sum, n):
    avg1 = (sum + arr[0] + arr[1]) // (n - 2) if n>3 else (arr[0])//n-2
    arr[n-1] = avg1
    arr[n-2] = avg1
    arr.sort()
    print(arr)
    return abs(arr[n-1]-arr[0])

def main2(arr):
        n = len(arr)
        if n <= 3:
            return 0

        arr.sort()
        total_sum = sum(arr)

        # Case 1: Replace 2 smallest (arr[0], arr[1])
        avg1 = (total_sum - arr[0] - arr[1]) / (n - 2)
        diff1 = max(arr[n - 1], avg1) - min(arr[2], avg1)

        # Case 2: Replace 2 largest (arr[n-2], arr[n-1])
        avg2 = (total_sum - arr[n - 1] - arr[n - 2]) / (n - 2)
        diff2 = max(arr[n - 3], avg2) - min(arr[0], avg2)

        # Case 3: Replace 1 smallest and 1 largest (arr[0], arr[n-1])
        avg3 = (total_sum - arr[0] - arr[n - 1]) / (n - 2)
        diff3 = max(arr[n - 2], avg3) - min(arr[1], avg3)

        return min(diff1, diff2, diff3)
if __name__ == "__main__":
    print(main([1,4,7,8]))
    print(main([1,4,5,7,8]))
    print(main([1,4,3]))
    print(main([1,2,100,200,300]))
    print(main2([8,28,42,58,75]))