class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        n = len(arr)
        cnt = 0
        res = 0
        for c in sorted(Counter(arr).values(), reverse=True):
            cnt += c
            res += 1
            if cnt << 1 >= n:
                break
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna