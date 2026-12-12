class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = m2 = 0
        for num in nums:
            a = abs(num)
            if a >= m1:
                m1, m2 = a, m1
            elif a >= m2:
                m2 = a
        return m1 * m2 * 100000

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna