class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(path, start, total):
            if total == target:
                res.append(path[:])
                return 
            for i in range(start, len(candidates)):
                if candidates[i] > target - total:
                    break
                path.append(candidates[i])
                backtrack(path, i, total + candidates[i])
                path.pop()
        
        candidates.sort()
        backtrack([], 0, 0)
        return res