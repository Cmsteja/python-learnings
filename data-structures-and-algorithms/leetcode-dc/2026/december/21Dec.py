

def main(s1,s2):
    n, m = len(s1), len(s2)
    memo = [[[-1] * (1999) for _ in range(m + 1)] for _ in range(n + 1)]

    def solve(i, j, diff):
        if i == n and j == m:
            return diff == 0
        if memo[i][j][diff + 999] != -1:
            return memo[i][j][diff + 999] == 1
        if i < n and s1[i].isdigit():
            num = 0
            for k in range(i, min(i + 3, n)):
                if not s1[k].isdigit():
                    break
                num = num * 10 + int(s1[k])
                if solve(k + 1, j, diff + num):
                    memo[i][j][diff + 999] = 1
                    return True

        if j < m and s2[j].isdigit():
            num = 0
            for k in range(j, min(m, j + 3)):
                if not s2[k].isdigit():
                    break
                num = num * 10 + int(s2[k])
                if solve(i, k + 1, diff - num):
                    memo[i][j][diff + 999] = 1
                    return True

        if (diff > 0 and j < m and s2[j].isalpha()):
            if solve(i, j + 1, diff - 1):
                memo[i][j][diff + 999] = 1
                return True

        if (diff < 0 and i < n and s1[i].isalpha()):
            if solve(i + 1, j, diff + 1):
                memo[i][j][diff + 999] = 1
                return True

        if (diff == 0 and i < n and j < m and s1[i] == s2[j]):
            if solve(i + 1, j + 1, diff):
                memo[i][j][diff + 999] = 1
                return True
        memo[i][j][diff + 999] = 0

        return False

    return solve(0, 0, 0)


if __name__ == '__main__':
    print(main("internationalization","i18n"))