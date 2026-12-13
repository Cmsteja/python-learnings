import sys


def main(s):
    n = len(s)
    if n<2:
        return s
    chars = list(s)
    for i in range(1,n,2):
        shift =  ord(chars[i-1])
        chars[i]= chr(int(chars[i])+shift)
    return "".join(chars)
if __name__ == '__main__':
    print(main("a1c2d3h"))