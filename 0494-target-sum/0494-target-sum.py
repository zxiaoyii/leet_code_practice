# p + n = sum
# p - n = target
# p = (sum + target) / 2
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        if (total + target) % 2 != 0 or total + target < 0:
            return 0
        p = (total + target) // 2

        dp = [0] * (p + 1)
        dp[0] = 1
        for num in nums:
            for j in range(p, num - 1, -1):
                dp[j] += dp[j - num]
        return dp[p]
