class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #-1,9,2,4 t = 4

        def tree_search(l, r, t):
            if (l > r):
                return -1
            mid = (l + r) // 2
            if (t == nums[mid]):
                return mid
            if (t < nums[mid]):
                return tree_search(l,mid-1,t)
            else:
                return tree_search(mid+1,r,t)

        return tree_search(0,len(nums)-1,target)
