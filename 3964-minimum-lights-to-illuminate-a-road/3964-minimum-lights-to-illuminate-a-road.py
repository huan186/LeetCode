class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        a = [0] * (n + 2)
        for i, v in enumerate(lights):
            a[max(1, i - v + 1)] += v
            a[min(n + 1, i + v + 2)] -= v
        res = 0
        print(a)
        for i in range(n):
            a[i + 1] += a[i]
            if a[i + 1] == 0:
                res += 1
                a[i + 1] = 1
                a[min(n + 1, i + 4)] -= 1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna