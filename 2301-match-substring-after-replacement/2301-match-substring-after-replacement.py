class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = [set() for _ in range(128)]
        for a, b in mappings:
            mp[ord(a)].add(b)

        n = len(sub)
        for i in range(len(s) - n + 1):
            if all(
                s[i + j] == c or s[i + j] in mp[ord(c)]
                for j, c in enumerate(sub)
            ):
                return True
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna