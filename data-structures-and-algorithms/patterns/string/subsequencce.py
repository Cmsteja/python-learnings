


# This logic is use to find if s is a subsequence of t or not
def main(s,t):
    i,j=0,0
    while i<len(s) and j<len(t):
        if s[i]==t[j]:
            i+=1
        j+=1
    if i==len(s):
        return True
    return False


if __name__ == "__main__":
    main()