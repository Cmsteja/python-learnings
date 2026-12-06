from itertools import accumulate

# Subarrays with odd sum
def main(nums):
    prefix = [0, *accumulate(nums)]
    total_count = 0
    odd_count = 0
    even_count = 1
    for i in range(1,len(prefix)):
        if prefix[i]%2!=0:
            total_count+=even_count
            odd_count+=1
        else:
            total_count+=odd_count
            even_count+=1
    return total_count
if __name__ =="__main__":
    print(main([1,2,3,4,5,6,7]))