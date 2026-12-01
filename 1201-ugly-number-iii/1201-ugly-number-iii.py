from math import gcd
class Solution:
    def nthUglyNumber(self, n, a, b, c):
        def lcm(x, y):
            return x * y // gcd(x, y)
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)
        def count(x):
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // abc
            )
        left = 1
        right = n * min(a, b, c)
        while left < right:
            mid = (left + right) // 2
            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1
        return left