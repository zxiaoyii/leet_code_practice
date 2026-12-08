import math
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        res = 1
        for k in range(1, m):
            res = res * (n - 1 + k) // k
        return res
