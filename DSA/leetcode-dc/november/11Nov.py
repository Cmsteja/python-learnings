


def main(cost1, cost2, costBoth, need1, need2):
    type1 = cost1*need1+cost2*need2
    type2 = max(need2, need1)* costBoth
    type3 = min(need1, need2)*costBoth + (need2 - min(need2, need1))* cost2 +(need1 - min(need2, need1))*cost1
    print(min(type2, type3, type1))


if __name__ == "__main__":
    main()