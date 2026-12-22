from collections import Counter


def main(s,k):
    cnt = sorted(Counter(s).values(), reverse=True)
    return len(s)-sum(cnt[:k])

if __name__ == "__main__":
    print(main("aabd",1))