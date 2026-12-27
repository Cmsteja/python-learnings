def main(bulbs):
    arr = [-1]*100
    for i in bulbs:
        arr[i-1] = -1* arr[i-1]
    ans = []
    print(arr)
    for i in range (len(arr)):
        if arr[i] != -1:
            ans.append(i+1)
    return ans

if __name__ == "__main__":
    print( main([10,20,30,10]))