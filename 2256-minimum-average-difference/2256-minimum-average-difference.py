class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        min_avg_diff = 10 ** 5 + 1
        res = 0
        s = 0
        for i in range(n):
            s += nums[i]
            diff = abs(s // (i + 1) - (total - s) // max(1, n - i - 1))
            if diff < min_avg_diff:
                min_avg_diff = diff
                res = i
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna