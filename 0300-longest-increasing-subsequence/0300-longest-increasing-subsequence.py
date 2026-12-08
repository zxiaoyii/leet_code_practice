class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n  # 每个元素至少可以自己构成子序列
        
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:  # 可以接在后面
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)