
def main(strs):
    mp = {}
    for i in strs:
        val = "".join(sorted(i))
        mp[val] = mp.get(val,[])
        mp[val].append(i)
    res = []
    for k,v in mp.items():
        res.append(v)
    print(res)




if __name__ == "__main__":
    main(["eat","tea","tan","ate","nat","bat"])