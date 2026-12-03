class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        res = []
        n = len(nums)
        num_set = set(nums)
        for i in range(1, n + 1):
            if not i in num_set:
                res.append(i)
        return res
        