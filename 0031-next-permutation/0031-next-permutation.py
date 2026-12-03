class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = len(nums) - 1
        k = -1
        while i > 0:
            if nums[i] > nums[i - 1]:
                k = i
                break
            i -= 1
        if k != -1:
            for j in range(len(nums) - 1, k - 1, -1):
                if nums[j] > nums[k - 1]:
                    nums[k - 1], nums[j] = nums[j], nums[k - 1]
                    break
        else:
            k = 0
        start, end = k, len(nums) - 1
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

        


                
            