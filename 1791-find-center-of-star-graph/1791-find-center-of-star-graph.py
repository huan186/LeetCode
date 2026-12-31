class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        seen = set()
        for u, v in edges:
            if u in seen:
                return u
            if v in seen:
                return v
            seen.add(u)
            seen.add(v)
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna