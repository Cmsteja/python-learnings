

# the main of this algorithm is to find the matching substring or a subarray with a given array by using
# Double Hashing Algorithm.
def main(subarray, arr):
    h1 = 0
    t = len(subarray)
    n = len(arr)
    BASE = 10**5+3
    MOD =10**9+7
    for i in subarray:
        h1 = (h1 * BASE +i)%MOD
    h2 =0
    for i in range(t):
        h2 = (h2 * BASE + i)
    for i in range(t,n,t):
        h2 = ((h2-pow(BASE,i)*arr[i])*BASE+arr[i+t])%MOD
        if h2 == h1:
            return i
    return -1




if __name__ == "__main__":
    main()