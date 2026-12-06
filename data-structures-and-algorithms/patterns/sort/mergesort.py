

def merge(arr1, arr2):
    n1 = len(arr1)
    n2 = len(arr2)
    merged_arr = []
    i,j=0,0
    while i<n1 and j<n2:
        if arr1[i]<arr2[j]:
            merged_arr.append(arr1[i])
            i+=1
        else:
            merged_arr.append(arr2[j])
            j+=1
    while i<n1:
        merged_arr.append(arr1[i])
        i+=1
    while j<n2:
        merged_arr.append(arr2[j])
        j+=1
    return merged_arr



def sort(arr, start, end):
    if start>=end:
        return[arr[start]]
    mid = (end+start)//2

    arr1 = sort(arr, start, mid)
    arr2 = sort(arr, mid+1, end)
    return merge(arr1, arr2)


if __name__ == "__main__":
    print(sort([1,4,3,2], 0, 3))