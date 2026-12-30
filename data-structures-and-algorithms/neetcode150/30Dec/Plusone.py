def main(digits):
    carry = 1
    n = len(digits)
    for i in range(n):
        total = digits[i]+carry
        carry = total//10
        digits[i] = total%10
    if carry == 1:
        digits.reverse()
        digits.append(1)
        digits.reverse()
        return digits
    return digits

if __name__ == '__main__':
    print(main([9,9,9,9]))
