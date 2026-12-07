class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        def match(i, j):
            # s 的第 i 个字符（下标 i-1）能否和 p 的第 j 个字符（下标 j-1）匹配
            if i == 0:
                return False
            return p[j - 1] == '.' or s[i - 1] == p[j - 1]

        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        for i in range(m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == '*':
                    dp[i][j] = dp[i][j - 2]                    # x* 匹配 0 次
                    if match(i, j - 1):
                        dp[i][j] = dp[i][j] or dp[i - 1][j]    # x* 匹配 1 次或更多
                else:
                    if match(i, j):
                        dp[i][j] = dp[i - 1][j - 1]
        return dp[m][n]