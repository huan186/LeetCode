class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        a = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                l = max(0, i - v)
                r = min(n, i + v + 1)
                a[l] += 1
                a[r] -= 1

        res = cur = 0

        for i in range(n):
            cur += a[i]

            if cur == 0:
                res += 1
                cur += 1
                a[min(n, i + 3)] -= 1

        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna