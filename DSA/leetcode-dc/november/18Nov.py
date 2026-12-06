
def main(s):
    n = len(s)
    minOps=0
    for i in range(0,n,2):
        if s[i]!=s[i+1]:
            minOps+=1
    return minOps
if __name__ == "__main__":
    print(main("10"))