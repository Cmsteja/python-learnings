from itertools import accumulate


def main(nums):
    n = len(nums)
    if n==1:
        return 0
    pref_sum_1 = [0, *accumulate(nums)][1:]
    pref_sum_2 = [0, *accumulate(nums[::-1])]
    pref_sum_2.reverse()
    pref_sum_2 = pref_sum_2[1:]
    ans = n
    mini = max(nums)
    for i in range(n):
        if n-i-1>0:
            diff = abs((pref_sum_1[i]//(i+1))-pref_sum_2[i]//(n-i-1))
        else:
            diff = abs(pref_sum_1[i]//(i+1))
        if diff<mini:
            mini = diff
            ans = i
        if diff == mini:
            ans = min(ans, i)
    return ans



if __name__ == "__main__":
    print(main([2,5,3,9,5,3]))