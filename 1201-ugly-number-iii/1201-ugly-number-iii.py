class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, ac)

        def valid(x):
            return (
                x // a + x // b + x // c + x // abc
                    - x // ab - x // ac - x // bc >= n
            )

        l, r = 1, min(a, b, c) * n

        while l < r:
            m = l + (r - l) // 2
            if valid(m):
                r = m
            else:
                l = m + 1

        return l

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna