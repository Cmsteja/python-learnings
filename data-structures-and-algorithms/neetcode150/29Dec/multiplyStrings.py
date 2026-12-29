
def main(nums1, nums2):
    m,n=len(nums1),len(nums2)
    res = [0]*(m+n)
    for i in range(m-1,-1,-1):
        for j in range(n-1,-1,-1):
            product = (ord(nums1[i])-ord('0'))*(ord(nums2[j])-ord('0'))
            total = product+res[i+j+1]
            p1 = i+j
            p2=i+j+1
            res[p2]=(total%10)
            res[p1]+=(total//10)
    print(res)
    ans=""
    for i in res:
        if not (i==0 and len(ans)==0):
            ans+=str(i)
    print(ans)
    return ans


if __name__ == '__main__':
    main("123","456")
