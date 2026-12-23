
def main(s):
    n = len(s)
    dp = [0]*(n+1)
    mp={}
    for i in range(1,n+1):
        dp[i] = dp[i-1]+(i-mp.get(s[i-1],0))
        mp[s[i-1]] = i
    return sum(dp)

def main2(s):
    n = len(s)
    total = 0
    curr=0
    mp={}
    for i in range(0,n):
        curr = curr+ i-mp.get(s[i],0)
        total += curr
        mp[s[i]]=curr
    return total


if __name__ == "__main__":
    print(main("abc"))