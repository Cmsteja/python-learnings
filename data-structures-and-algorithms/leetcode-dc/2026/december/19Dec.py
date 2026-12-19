
def main(s, words):
    t = ""
    for i in words:
        t+=i
        if t ==s:
            return True
    return False

if __name__ == '__main__':
    print(main("iloveleetcode",["i","love","leetcode","apples"]))