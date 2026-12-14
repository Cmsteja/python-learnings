from collections import deque


def main(temp):
    stack = deque()
    ans  = []
    n = len(temp)
    for i in range(n):
        for j in range(i+1,n):
            if temp[j]>temp[i]:
                ans.append(j-i)
                break
            else:
                if j == n-1:
                    ans.append(0)
    ans.append(0)
    print(ans)

def optimised(temps):
    n = len(temps)
    stack = deque()
    ans = [0]*n
    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]]<temp:
            index = stack.pop()
            ans[index]= i-index
        stack.append(i)
    print(ans)

def nextLeft(prices):
    n = len(prices)
    stack = deque()
    ans = [0]*n
    for i, price in enumerate(prices):
        while stack and prices[stack[-1]]<=price:
            stack.pop()
        if not stack:
            ans[i]=1
        else:
            ans[i]=i-stack[-1]
        stack.append(i)
    print(ans)

if __name__ == "__main__":
    nextLeft([100, 80, 60, 70, 60, 75, 85])