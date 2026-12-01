from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // gcd(x, y) * y

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def count_up_to(x: int) -> int:
            return (
                x // a + x // b + x // c
                - x // ab - x // ac - x // bc
                + x // abc
            )

        left, right = 1, 2 * 10**9
        while left < right:
            mid = (left + right) // 2
            if count_up_to(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left