
# 2086. Minimum Number of Food Buckets to Feed the Hamsters

# You are given a 0-indexed string hamsters where hamsters[i] is either:
#
# 'H' indicating that there is a hamster at index i, or
# '.' indicating that index i is empty.
# You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.
#
# Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

def main(hamsters):
    n = len(hamsters)
    i, ans = 0,0
    while i<n:
        if hamsters[i]=='H':
            if i+1<n and hamsters[i+1]=='.':
                ans+=1
                i+=2
            elif i-1>0 and hamsters[i-1]=='.':
                ans+=1
            else:
                return -1
        i+=1
    return ans


if __name__ =="__main__":
    print(main("H..H"))