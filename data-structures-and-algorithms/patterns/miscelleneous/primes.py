

def main(n):
    ans = []
    for i in range(2,n):
        isPrime = True
        for d in range(2, int(i**0.5)+1):
            if i%d==0:
                isPrime = False
                break
        if isPrime:
            ans.append(i)
    print(ans)

    ans = [ i for i in range(2,n) if all(i%d!=0 for d in range(2,int(i**0.5)+1))]
    print(ans)

if __name__  == "__main__":
    main(100)