class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return list(sorted(b for b, c in Counter(bulbs).items() if c & 1))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna