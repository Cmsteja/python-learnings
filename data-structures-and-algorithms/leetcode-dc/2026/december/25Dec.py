#
# There is a room with n bulbs labeled from 1 to n that all are turned on initially, and four buttons on the wall. Each of the four buttons has a different functionality where:
#
# Button 1: Flips the status of all the bulbs.
# Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
# Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
# Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).
# You must make exactly presses button presses in total. For each press, you may pick any of the four buttons to press.
# Given the two integers n and presses, return the number of different possible statuses after performing all presses button presses.
# from docutils.parsers.rst import states


def main(n, presses):
    def buildMasks(n):
        all_mask = (1 << n) - 1
        even_mask = 0
        odd_mask = 0
        three_k_mask = 0
        for i in range(n):
            bit = (1 << i)
            if i%2 == 1:
                even_mask |=bit
            else:
                odd_mask |= bit
            if i%3 == 0:
                three_k_mask |= bit
        return [all_mask, even_mask, odd_mask, three_k_mask]
    if (presses==0):
        return 1
    bits = min(n,6)
    masks = buildMasks(n)
    states = {(1<<n)-1}
    for i in range(presses):
        next_states = set()
        for i in states:
            for m in masks:
                next_states.add(m ^ i)
        states = next_states
    return states






if __name__ == "__main__":
     print(main(4,1))
     m =100
     print(bin(m))
