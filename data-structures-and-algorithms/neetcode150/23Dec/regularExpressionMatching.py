

def main(s,p):
    m,n =len(s),len(p)
    memo = [[-1 for _ in range(n+1)] for _ in range(m+1)]

    def solve(i,j):
        if memo[i][j]!=-1:
            return memo[i][j]
        if j==n:
            return i==m
        first_match = i<m and (s[i]==p[j] or p[j]==".")
        if j+1<n and p[j+1]=="*":
            ans = solve(i,j+2) or (first_match and solve(i+1,j))
        else:
            ans = first_match and solve(i+1,j+1)
        memo[i][j]=ans
        return ans
    return solve(0,0)

if __name__ == "__main__":
    print(main("aab","c*a*b"))