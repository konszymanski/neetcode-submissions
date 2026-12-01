class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merge_sort(left, right):
            if left < right:
                mid = (left + right) // 2
                merge_sort(left, mid)
                merge_sort(mid + 1, right)
                merge(left, mid, right)

        def merge(left, mid, right):
            i, j = left, mid + 1
            B = []
            while i <= mid and j <= right:
                if nums[i] <= nums[j]:
                    B.append(nums[i]); i += 1
                else:
                    B.append(nums[j]); j += 1
            nums[left:right + 1] = B + nums[i:mid + 1] + nums[j:right + 1]

        merge_sort(0, len(nums) - 1)
        return nums