class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique_charact = set()
        left = 0
        number = 0
        for right in range(len(s)):
            while s[right] in unique_charact:
                unique_charact.remove(s[left])
                left += 1
            unique_charact.add(s[right])
            if right - left + 1 > number:
                number = right - left + 1
        return number