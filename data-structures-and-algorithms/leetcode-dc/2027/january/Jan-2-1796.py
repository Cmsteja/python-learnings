def main(s):
    s = "".join(sorted(s,reverse=True))
    print(s)
    arr = [0]*10
    for i in s:
        if ord('0')<=ord(i)<=ord('9'):
           arr[int(i)]+=1
    print(arr)
    count = 0
    for i in range(9,-1,-1):
        if arr[i]>=1:
            count+=1
        if count==2:
            return i
    return -1


if __name__ == "__main__":
    print(main("dfa12321afd"))