class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range((len(s) + 1) // 2):
            if s[i] == s[-i - 1]:
                return i
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna