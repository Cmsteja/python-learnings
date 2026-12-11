
def main(s, t):
    n,p = len(t), len(s)
    a,b =0,0
    if p>n:
        return False
    for c in t:
        if a<p and s[a]==c:
            a+=1
        a = max(a, b+1)
        if b<p and s[b]==c:
            b+=1
        if a>=p:
            return True
        print(a,b)
    return False

if __name__ == "__main__":
    print(main("qa","chatq"))