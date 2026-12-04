class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        total = 0
        res = 0
        for num in nums:
            total += num
            if total - k in prefix:
                res += prefix[total - k]
            prefix[total] += 1
        return res

