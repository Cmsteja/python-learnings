from collections import defaultdict


def main(nums, operations):
    mp2 = defaultdict(int)
    for i in range(len(nums)):
        mp2[nums[i]]=i

    for i,j in operations:
        index = mp2[i]
        nums[index] = j
        mp2.pop(i,None)
    print(nums)

if __name__ == "__main__":
    nums = [1,2]
    operations = [[1,3],[2,1],[3,2]]
    main(nums,operations)