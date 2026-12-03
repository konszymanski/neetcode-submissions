class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0
        for n in s:
            if n - 1 not in s:
                k = 1
                while n + k in s:
                    k += 1
                best = max(best, k)
        return best