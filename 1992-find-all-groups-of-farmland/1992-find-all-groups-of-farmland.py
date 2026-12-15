class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            j = 0
            while j < n:
                if land[i][j] == 1:
                    i2 = i
                    while i2 < m and land[i2][j] == 1:
                        i2 += 1
                    j2 = j
                    while j2 < n and land[i][j2] == 1:
                        j2 += 1
                    res.append([i, j, i2 - 1, j2 - 1])
                    for i3 in range(i, i2):
                        for j3 in range(j, j2):
                            land[i3][j3] = 0
                j += 1
        return res



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna