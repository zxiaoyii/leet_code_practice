from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails = []
        for x in nums:
            i = bisect_left(tails, x)     # 第一个 >= x 的位置
            if i == len(tails):
                tails.append(x)
            else:
                tails[i] = x
        return len(tails)