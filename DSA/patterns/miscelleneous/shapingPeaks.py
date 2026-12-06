

def shapingPeaks(nums1,nums2,k1,k2):
    k = k1+k2
    n = len(nums1)
    diff = []
    if n<k:
        return 0
    for i in range(n):
        diff.append(abs(nums2[i]-nums1[i]))
    diff.sort(reverse=True)
    max_diff = max(diff)
    count = [0]*(max_diff+1)
    for i in diff:
        count[i]+=1
    print(diff)

    for i in range(max_diff,0,-1):
        if count[i]==0:
            continue
        take = min(k,count[i])
        count[i]-=take
        count[i-1]+=take
        k = k-take
        if k == 0:
            break
    ans = 0
    print(count)
    for i in range(max_diff+1):
        if count[i]>0:
            ans = ans+count[i]*i*i
    return ans




if __name__ =="__main__":
    nums1 =[1,2,3,4]
    nums2 = [2,10,20,19]
    k1 =0
    k2 = 0
    print(shapingPeaks(nums1,nums2,k1,k2))