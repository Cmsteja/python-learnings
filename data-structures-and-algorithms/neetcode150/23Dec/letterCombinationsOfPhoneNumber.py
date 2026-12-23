
def main(digits):
    n = len(digits)
    ans = []
    mp = {
        2: ["a", "b", "c"],
        3: ["d", "e", "f"],
        4: ["g", "h", "i"],
        5: ["j", "k", "l"],
        6: ["m", "n", "o"],
        7: ["p", "q", "r", "s"],
        8: ["t", "u", "v"],
        9: ["w", "x", "y", "z"]
    }
    def solve(index, s):
        if index == n:
            ans.append(s)
            return
        for i in mp[int(digits[index])]:
            solve(index + 1, s + i)
    solve(0, "")
    return ans


if __name__ == '__main__':
    print( main("23"))