

def main(n):
    ans = []
    def solve(s,l,r):
        if len(s)==n*2:
            ans.append(s)
        if l<n:
            solve(s+"(",l+1,r)
        if r<l:
            solve(s+")",l,r+1)

    solve("",0,0)
    print(ans)
if __name__ == "__main__":
    main(4)