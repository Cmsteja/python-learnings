

# Design an algorithm that accepts a stream of integers and retrieves the product of the last k integers of the stream.
#
# Implement the ProductOfNumbers class:
#
# ProductOfNumbers() Initializes the object with an empty stream.
# void add(int num) Appends the integer num to the stream.
# int getProduct(int k) Returns the product of the last k numbers in the current list. You can assume that always the current list has at least k numbers.
# The test cases are generated so that, at any time, the product of any contiguous sequence of numbers will fit into a single 32-bit integer without overflowing.

class ProductOfNumbers:
    nums = []
    lastZero = -1
    prefix = [1]

    def __init__(self):
        self.lastZero = 0
        self.nums = []

    def add(self, num: int) -> None:
        n = len(self.nums)
        if num!=0:
            self.nums.append(num)
        else:
            self.nums.append(1)
            self.lastZero=len(self.nums)-1
        self.prefix.append(self.prefix[n - 1] * num)



    def getProduct(self, k: int) -> int:
        n = len(self.nums)
        if self.lastZero<=n-k-1 and self.lastZero<n:
            return self.prefix[n]//self.prefix[n-k-1]
        return 0



if __name__ == "__main__":
    obj = ProductOfNumbers()
