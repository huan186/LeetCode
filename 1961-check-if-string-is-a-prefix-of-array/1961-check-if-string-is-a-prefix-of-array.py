class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i, n = 0, len(s)
        for w in words:
            m = len(w)
            if i + m > n:
                return False
            for j in range(m):
                if s[i + j] != w[j]:
                    return False
            i += m
            if i == n:
                return True
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna