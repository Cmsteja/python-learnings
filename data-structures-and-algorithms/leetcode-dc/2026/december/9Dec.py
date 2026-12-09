
# 2301. Match Substring After Replacement
# You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:
#
# Replace a character oldi of sub with newi.
# Each character in sub cannot be replaced more than once.
#
# Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.
#
# A substring is a contiguous non-empty sequence of characters within a string.

def main(s, sub, mappings):
    n, t = len(s), len(sub)
    if t==0:
        return True
    if t>n:
        return False
    allowed = {(old, new) for old, new in mappings}
    for i in range(n-t+1):
        matches = True
        for j in range(t):
            sc = s[i+j]
            tc = s[j]
            if sc!=tc and (sc,tc) not in allowed:
                matches = False
                break
        if matches:
            return True
    return False


if __name__ == "__main__":
    main("fool3e7bar","leet",[["e","3"],["t","7"],["t","8"]])