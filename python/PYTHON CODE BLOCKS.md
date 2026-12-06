# Python code patterns

Small, reusable patterns for problem solving. Prefer standard-library functions; the implementations below explain the logic.

## Prefix sums — fast range totals

```python
from itertools import accumulate

values = [2, 4, 6]
prefix = [0, *accumulate(values)]  # [0, 2, 6, 12]
left, right = 1, 3
range_total = prefix[right] - prefix[left]  # 10: values[1:3]
```

Build in O(n); each range sum is O(1). The leading zero handles ranges starting at index zero. `right` is exclusive.

## GCD and LCM — use the standard library

```python
import math

numbers = [12, 18, 24]
common_divisor = math.gcd(*numbers)  # 6
common_multiple = math.lcm(*numbers)  # 72
```

`*numbers` unpacks the list into positional arguments. These multi-argument forms require Python 3.9+. Results are non-negative; an LCM with any zero input is zero.

## Euclid's algorithm — understand the implementation

GCD uses `gcd(a, b) = gcd(b, a % b)`. For nonzero inputs, LCM follows from `gcd(a, b) × lcm(a, b) = abs(a × b)`.

```python
def gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs((a // gcd(a, b)) * b)
```

The zero check prevents division by zero for `lcm(0, 0)`. Normalising signs keeps results consistent with `math.gcd` and `math.lcm`.

## Bit operations — lowest set bit

```python
n = 12  # Binary: 1100
without_lowest_bit = n & (n - 1)  # 8: 1000
lowest_bit = n & -n  # 4: 0100
is_power_of_two = n > 0 and (n & (n - 1)) == 0  # False
```

For positive integers, `n & (n - 1)` clears the lowest set bit; `n & -n` isolates it. Your original `(n & (n - 1)) ^ n` also isolates it. At zero, both bit operations return zero; the power-of-two check must exclude zero.

Related: [[python/syllabus|Python learning plan]].
