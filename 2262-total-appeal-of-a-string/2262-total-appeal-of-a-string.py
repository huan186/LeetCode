class Solution:
    def appealSum(self, s: str) -> int:
        res = 0
        n = len(s)
        last = {}
        for i, c in enumerate(s):
            res += (i - last.get(c, -1)) * (n - i)
            last[c] = i
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna