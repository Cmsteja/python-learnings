

def main(lights):
    n = len(lights)

    arr = [0]*n
    i = 0
    while i<n:
        if lights[i] !=0:
            mini = max(i-lights[i],0)
            maxi = min(n-1, i+lights[i])
            j = mini
            while j<=maxi:
                if lights[j]!=0:
                    maxi = min(n-1, i+lights[j])
                    temp_min = max(0, i-lights[j])
                    while temp_min<mini:
                        arr[temp_min]=1
                        temp_min+=1
                arr[j]=1
                j+=1
            i=maxi+1
        else:
            i+=1
    print(arr)
    i,count=0,0
    while i<n:
        if arr[i]==0:
            count+=1
            i+=3
        else:
            i+=1
    return count

if __name__ == "__main__":
    print(main([0,0,1,1,4]))