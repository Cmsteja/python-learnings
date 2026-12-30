def main(arr,k):
    mp ={}
    for i in arr:
        mp[i]=mp.get(i,0)
        mp[i]+=1
    count = 0
    for key, value in mp.items():
        if value==1:
            count+=1
            if count==k:
                return key


    return ""


if __name__ == '__main__':
    print(main(["d","b","c","b","c","a"],2))