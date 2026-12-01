from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        counter = Counter(nums)
        sorted_counter = sorted(counter.items(), key=lambda item: item[1],reverse=True)
        for i in range(k):
            result.append(sorted_counter[i][0])
        return result