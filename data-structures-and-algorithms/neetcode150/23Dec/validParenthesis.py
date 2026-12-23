from collections import deque

def main(s):
    stac = deque()
    for i in s:
        if stac and i == ')' and stac[-1] == '(':
            stac.pop()
            continue
        if stac and i == '}' and stac[-1] == '{':
            stac.pop()
            continue
        if stac and i == ']' and stac[-1] == '[':
            stac.pop()
            continue
        stac.append(i)
    return len(stac) == 0
if __name__ == "__main__":
    print(main("]"))