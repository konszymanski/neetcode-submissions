class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        first = []
        second = []
        for z1 in s:
            first.append(z1)
        for z2 in t:
            second.append(z2)    
        first.sort()
        second.sort()
        if (first == second):
            return True
        return False