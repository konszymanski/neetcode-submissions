class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_matrix = sorted(intervals)
        new_intervals = [sorted_matrix[0]]
        for i in range(1,len(sorted_matrix)):
            #overlapping (z new intervals)
            if sorted_matrix[i][0] <= new_intervals[-1][1]:   # początek bieżącego ≤ koniec ostatniego
                new_intervals[-1][1] = max(sorted_matrix[i][1],new_intervals[-1][1])
            #no overlapping
            else:
                new_intervals.append(sorted_matrix[i])
        return new_intervals