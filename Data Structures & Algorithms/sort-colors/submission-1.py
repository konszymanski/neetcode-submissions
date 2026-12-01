class Solution:
    def sortColors(self, nums: List[int]) -> None:
        k = 0
        for n in nums:
            if n > k:
                k = n

        counter = [0] * (k + 1)
        for j in range(len(nums)):
            counter[nums[j]] += 1

        for i in range(1, k + 1):
            counter[i] += counter[i - 1]

        B = [0] * len(nums)
        for j in range(len(nums) - 1, -1, -1):
            counter[nums[j]] -= 1
            B[counter[nums[j]]] = nums[j]

        nums[:] = B