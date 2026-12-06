
# 3884. First Matching Character From Both Ends
# You are given a string s of length n consisting of lowercase English letters.
#
# Return the smallest index i such that s[i] == s[n - i - 1].
#
# If no such index exists, return -1.
def main(s):
    left, right = 0, len(s)-1
    while left<=right:
        if s[left]==s[right]:
            return left
        left+=1
        right-=1
    return -1
if __name__ == "__main__":
    print(main("abcacbd"))