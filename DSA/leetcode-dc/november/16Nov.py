

def main(s, k):
    n = len(s)
    if n<=k:
        return s
    nums = [int(digit) for digit in s]
    ans  = ""
    for i in range(0,n,k):
        concat = sum(nums[i:i+k])
        ans+=str(concat)
    return main(ans, k)
if __name__ == "__main__":
    print(main("123425",2))