

def main(s):
    n = len(s)
    def expand(l,r):
        while l >= 0 and r < n and s[l] == s[r]:
            l -=1
            r +=1
        return s[l+1:r]
    longest =""
    for l in range(n):
        odd_pal = expand(l,l)
        if len(odd_pal) > len(longest):
            longest = odd_pal
        even_pal = expand(l,l+1)
        if len(even_pal) > len(longest):
            longest = even_pal
    return longest


if __name__ == '__main__':
    print(main("bbcsdaads"))