def main(stones):
    stones.sort(reverse=True)
    t1, t2 = stones[0], stones[1]
    while len(stones)>1:
        stones.pop(0)
        stones.pop(0)
        stones.append(abs(t1-t2))
    return stones[0]
if __name__ == "__main__":
    print(main([4,8]))