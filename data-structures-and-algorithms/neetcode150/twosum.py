

def main(nums, target):
    n = len(nums)
    mp = {}
    for i in range(n):
        if mp.get(target-nums[i],-1)!=-1:
            return [i, mp.get(target-nums[i])]
        mp[nums[i]] = i
    return None


if __name__ == '__main__':
    print(main([2,7,11,15],9))
