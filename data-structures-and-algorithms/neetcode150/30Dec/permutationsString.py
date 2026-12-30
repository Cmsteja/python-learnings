import sys


def main(s1,s2):
    freq = [0]*26
    n1,n2= len(s1),len(s2)
    if n1>n2:
        return False
    for i in range(n1):
        freq[ord(s1[i])-97]+=1
        freq[ord(s2[i])-97]-=1

    matches = sum([1 for x in freq if x==0])
    if matches == 26:
        return True

    for j in range(n1,n2):
        # add char]
        if freq[ord(s2[j])-97]==0:
            matches-=1
        freq[ord(s2[j])-97]-=1
        if freq[ord(s2[j])-97]==0:
            matches+=1
        # remove char
        if freq[ord(s2[j-n1])-97]==0:
            matches-=1
        freq[ord(s2[j-n1])-97]+=1
        if freq[ord(s2[j-n1])-97]==0:
            matches+=1
        if matches == 26:
            return True
    return False

if __name__ == '__main__':
    print(main("ab","eidbcaooo"))
